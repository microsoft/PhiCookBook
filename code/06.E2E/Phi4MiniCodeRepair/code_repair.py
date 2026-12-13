"""Compare independent sampling with execution-feedback repair for Phi-4 mini."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import re
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Protocol


SAMPLING = {"do_sample": True, "temperature": 0.7, "top_k": 40, "top_p": 0.95}


@dataclass
class Generation:
    text: str
    output_tokens: int


class Engine(Protocol):
    def encode(self, prompt: str) -> list[int]: ...

    def generate(self, prompt: str, max_new_tokens: int, seed: int) -> Generation: ...


class PhiEngine:
    def __init__(self, model_path: Path, threads: int):
        import onnxruntime_genai as og

        self.og = og
        config = og.Config(str(model_path))
        config.overlay(json.dumps({
            "model": {"decoder": {"session_options": {
                "intra_op_num_threads": threads, "inter_op_num_threads": 1,
            }}},
        }))
        self.model = og.Model(config)
        self.tokenizer = og.Tokenizer(self.model)

    def encode(self, prompt: str) -> list[int]:
        return self.tokenizer.encode(prompt).tolist()

    def generate(self, prompt: str, max_new_tokens: int, seed: int) -> Generation:
        tokens = self.encode(prompt)
        params = self.og.GeneratorParams(self.model)
        params.set_search_options(
            max_length=len(tokens) + max_new_tokens,
            random_seed=seed, **SAMPLING,
        )
        generator = self.og.Generator(self.model, params)
        generator.append_tokens(tokens)
        while not generator.is_done():
            generator.generate_next_token()
        output = generator.get_sequence(0)[len(tokens):]
        return Generation(self.tokenizer.decode(output), len(output))


def extract_code(text: str) -> str:
    blocks = re.findall(r"```(?:python)?[ \t]*\n(.*?)```", text, re.DOTALL)
    code = blocks[0] if blocks else text
    return code.strip().removesuffix("<|end|>").strip()


def docker_check(
    code: str, entry_point: str, tests: list[dict], image: str, timeout: float,
) -> dict:
    """Run one candidate in a task-owned, resource-limited Linux container."""
    if not tests or any(
        "args" not in test or ("expected" not in test and "expected_error" not in test)
        for test in tests
    ):
        raise ValueError("Tests require args and either expected or expected_error")
    payload = json.dumps({"code": code, "entry_point": entry_point, "tests": tests})
    script = f"""
import copy
import json
data = json.loads({payload!r})
namespace = {{}}
results = []
_missing = object()


def same(left, right):
    # Python equality treats 1 == 1.0 == True; mutation checks must not.
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        right_keys = {{key: key for key in right}}
        return len(left) == len(right) and all(
            same(key, right_keys.get(key, _missing)) and same(value, right[key])
            for key, value in left.items()
        )
    if isinstance(left, (list, tuple)):
        return len(left) == len(right) and all(map(same, left, right))
    return left == right or (left != left and right != right)

try:
    exec(compile(data["code"], "<candidate>", "exec"), namespace)
    function = namespace[data["entry_point"]]
    for test in data["tests"]:
        arguments_before = copy.deepcopy((test["args"], test.get("kwargs", {{}})))
        try:
            actual = function(*test["args"], **test.get("kwargs", {{}}))
        except Exception as exc:
            unchanged = same((test["args"], test.get("kwargs", {{}})), arguments_before)
            results.append({{"passed": (type(exc).__name__ == test.get("expected_error")
                                       and (unchanged or not test.get("preserve_args", True))),
                             "arguments_unchanged": unchanged,
                             "error": type(exc).__name__ + ": " + str(exc)[:300]}})
        else:
            if "expected" not in test and "expected_error" not in test:
                raise ValueError("A test requires expected or expected_error")
            expected = test.get("expected")
            unchanged = same((test["args"], test.get("kwargs", {{}})), arguments_before)
            passed = (actual == expected and "expected_error" not in test
                      and (unchanged or not test.get("preserve_args", True)))
            results.append({{"passed": bool(passed), "actual": repr(actual)[:300],
                             "expected": repr(expected)[:300], "arguments_unchanged": unchanged}})
except Exception as exc:
    results = [{{"passed": False, "error": type(exc).__name__ + ": " + str(exc)[:300]}}
               for _ in data["tests"]]
with open("/tmp/verdict.json", "w") as output:
    json.dump({{"passed": sum(r["passed"] for r in results),
                "total": len(data["tests"]), "details": results}}, output)
"""
    created = subprocess.run([
        "docker", "create", "--pull", "never", "-i", "--network", "none", "--read-only",
        "--label", "org.phicookbook.sample=code-repair",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "--user", "65534:65534", "--log-driver", "none",
        "--memory", "256m", "--cpus", "1", "--pids-limit", "32",
        "--ulimit", "fsize=65536:65536",
        "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m,mode=1777",
        image, "sleep", "infinity",
    ], check=True, capture_output=True, text=True)
    container_id = created.stdout.strip()
    try:
        subprocess.run(
            ["docker", "start", container_id],
            check=True, capture_output=True, text=True,
        )
        try:
            completed = subprocess.run(
                ["docker", "exec", "-i", container_id, "sh", "-c",
                 "python -I >/tmp/stdout 2>/tmp/stderr; printf '%s' \"$?\""],
                input=script, capture_output=True, text=True, timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return {"passed": 0, "total": len(tests), "details": [],
                    "error": "execution timeout"}
        completed.check_returncode()
        inspected = subprocess.run(
            ["docker", "inspect", "--format", "{{json .State}}", container_id],
            check=True, capture_output=True, text=True,
        )
        state = json.loads(inspected.stdout)
        if state["OOMKilled"]:
            return {"passed": 0, "total": len(tests), "details": [],
                    "error": "execution exceeded its memory limit"}
        if not state["Running"]:
            raise RuntimeError(f"Unexpected sandbox state: {state['Status']}")
        exit_code = int(completed.stdout)
        if exit_code != 0:
            return {"passed": 0, "total": len(tests), "details": [],
                    "error": f"execution exited {exit_code}"}
        verdict_output = subprocess.run(
            ["docker", "exec", container_id, "head", "-c", "65536", "/tmp/verdict.json"],
            capture_output=True, timeout=timeout,
        )
        if verdict_output.returncode != 0:
            if b"No such file or directory" not in verdict_output.stderr:
                verdict_output.check_returncode()
            return {"passed": 0, "total": len(tests), "details": [],
                    "error": "execution produced no verdict"}
        try:
            result = json.loads(verdict_output.stdout)
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            return {"passed": 0, "total": len(tests), "details": [],
                    "error": f"invalid execution verdict: {exc}"}
        if (not isinstance(result, dict) or result.get("total") != len(tests)
                or type(result.get("passed")) is not int
                or not 0 <= result["passed"] <= len(tests)):
            raise ValueError("Checker returned an inconsistent test verdict")
        return result
    finally:
        subprocess.run(
            ["docker", "rm", "-f", container_id],
            check=True, capture_output=True, text=True,
        )


def prompt_for(task: dict, previous: dict | None, plan: bool = False) -> str:
    request = (
        f"Implement {task['entry_point']} in Python using only the standard library.\n"
        f"{task['prompt']}\nVisible examples:\n"
        f"{json.dumps(task['visible_tests'], ensure_ascii=True)}"
    )
    if task.get("preserve_args", True):
        request += (
            "\nDo not modify the input arguments: every argument, including nested "
            "lists and dictionaries, must keep its original values, element types, "
            "and order after the call, even when an exception is raised."
        )
    else:
        request += "\nThe function may modify its input arguments."
    if previous is not None:
        request += (
            "\nThe previous implementation is incorrect. Write a complete corrected "
            "replacement; you may rewrite the algorithm from scratch. Check every "
            "visible example mentally before returning code. A false arguments_unchanged "
            "flag means the function mutated its inputs. Do not include test calls.\n"
            f"Previous code:\n{previous['code']}\n"
            f"Visible-test feedback:\n{json.dumps(previous['visible'])}"
        )
    if plan:
        request += (
            "\nBegin with a short algorithm plan in Python comments, addressing "
            "the specification's edge cases and required exceptions. Then implement "
            "the plan. Return a complete replacement, not a patch."
        )
    return (
        "<|system|>Return only a complete Python implementation. "
        "Do not include test calls, prints, or explanations outside Python comments."
        "<|end|><|user|>" + request + "<|end|><|assistant|>"
    )


def solve(
    task: dict, engine: Engine, checker: Callable[[str, str, list[dict]], dict],
    policy: str, token_budget: int, max_new_tokens: int, attempts: int, seed: int,
) -> dict:
    if policy not in {"baseline", "feedback"}:
        raise ValueError("policy must be baseline or feedback")
    if min(token_budget, max_new_tokens, attempts) <= 0:
        raise ValueError("token budget, generation limit, and attempts must be positive")
    if not task["visible_tests"]:
        raise ValueError("At least one visible test is required for candidate selection")
    records = []
    remaining = token_budget
    best = None
    stop_reason = "attempt_limit"
    # Only visible tests can affect prompting, selection, or early stopping.
    public_task = {key: task[key] for key in ("entry_point", "prompt", "visible_tests")}
    # The argument-preservation rule is a scored requirement, so both policies
    # receive it; it reveals no hidden inputs or expected values.
    public_task["preserve_args"] = any(
        test.get("preserve_args", True)
        for test in task["visible_tests"] + task["hidden_tests"]
    )
    for attempt in range(attempts):
        previous = records[-1] if records and policy == "feedback" else None
        prompt = prompt_for(public_task, previous, plan=policy == "feedback")
        input_tokens = len(engine.encode(prompt))
        if input_tokens >= remaining:
            stop_reason = "token_budget"
            break
        allowed = min(max_new_tokens, remaining - input_tokens)
        start = time.monotonic()
        generation = engine.generate(prompt, allowed, seed + attempt)
        if not 0 <= generation.output_tokens <= allowed:
            raise ValueError("Model exceeded its allocated output-token budget")
        remaining -= input_tokens + generation.output_tokens
        code = extract_code(generation.text)
        visible = checker(code, task["entry_point"], task["visible_tests"])
        if (visible.get("total") != len(task["visible_tests"])
                or not isinstance(visible.get("passed"), int)
                or not 0 <= visible["passed"] <= visible["total"]):
            raise ValueError("Checker returned an inconsistent visible-test verdict")
        record = {
            "attempt": attempt, "seed": seed + attempt, "input_tokens": input_tokens,
            "output_tokens": generation.output_tokens, "code": code,
            "output_limit": allowed,
            "visible": visible, "elapsed_seconds": time.monotonic() - start,
        }
        records.append(record)
        if best is None or visible["passed"] > best["visible"]["passed"]:
            best = record
        if visible["passed"] == visible["total"]:
            stop_reason = "visible_pass"
            break
    return {
        "task_id": task["id"], "policy": policy, "seed": seed,
        "token_budget": token_budget, "tokens_used": token_budget - remaining,
        "status": "selected" if best else "budget_exhausted",
        "stop_reason": stop_reason,
        "visible_executions": len(records),
        "selected_code": best["code"] if best else None,
        "attempts": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-path", type=Path, required=True)
    parser.add_argument("--model-revision", required=True)
    parser.add_argument("--tasks", type=Path, default=Path(__file__).with_name("tasks.jsonl"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--split", choices=["dev", "heldout"], default="dev")
    parser.add_argument("--policy", choices=["baseline", "feedback", "both"], default="both")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--token-budget", type=int, default=1800)
    parser.add_argument("--max-new-tokens", type=int, default=384)
    parser.add_argument("--attempts", type=int, default=4)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--image", default="python:3.12-slim")
    args = parser.parse_args()
    if min(args.threads, args.token_budget, args.max_new_tokens, args.attempts) <= 0:
        parser.error("Thread count and all budgets must be positive")
    if args.output.exists():
        parser.error("Output already exists; choose a new path to preserve experiment records")
    task_bytes = args.tasks.read_bytes()
    tasks = [
        json.loads(line) for line in task_bytes.decode("utf-8").splitlines()
        if line.strip()
    ]
    tasks = [task for task in tasks if task["split"] == args.split]
    if not tasks:
        parser.error("No tasks match the selected split")
    if len({task["id"] for task in tasks}) != len(tasks):
        parser.error("Task IDs must be unique within a split")
    if any(not task["hidden_tests"] for task in tasks):
        parser.error("Every task must have hidden evaluation tests")
    # Require a pre-pulled image; evaluation never downloads images implicitly.
    image = subprocess.run(["docker", "image", "inspect", args.image],
                           check=True, capture_output=True)
    image_id = json.loads(image.stdout)[0]["Id"]
    configuration = {
        "model_path": str(args.model_path), "model_revision": args.model_revision,
        "runtime_version": importlib.metadata.version("onnxruntime-genai"),
        "tasks_sha256": hashlib.sha256(task_bytes).hexdigest(),
        "implementation_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "image_id": image_id, "sampling": SAMPLING,
        "attempt_limit": args.attempts, "max_new_tokens": args.max_new_tokens,
        "threads": args.threads,
    }
    engine = PhiEngine(args.model_path, args.threads)

    def checker(code, entry_point, tests):
        return docker_check(code, entry_point, tests, image_id, 10)

    policies = ["baseline", "feedback"] if args.policy == "both" else [args.policy]
    with args.output.open("x", encoding="utf-8") as output:
        for task in tasks:
            for policy in policies:
                result = solve(
                    task, engine, checker, policy, args.token_budget,
                    args.max_new_tokens, args.attempts, args.seed,
                )
                result["split"] = args.split
                result["configuration"] = configuration
                result["hidden"] = (
                    checker(result["selected_code"], task["entry_point"], task["hidden_tests"])
                    if result["selected_code"] is not None else
                    {"passed": 0, "total": len(task["hidden_tests"]), "error": "no candidate"}
                )
                output.write(json.dumps(result) + "\n")
                output.flush()
                print(f"{task['id']} {policy}: "
                      f"{result['hidden']['passed']}/{result['hidden']['total']} hidden; "
                      f"{result['tokens_used']} tokens", flush=True)


if __name__ == "__main__":
    main()
