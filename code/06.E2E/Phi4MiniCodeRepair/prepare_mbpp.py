"""Export a reproducible, explicitly non-standard MBPP literal-call subset."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import random
import sys
import urllib.request
from collections import Counter
from pathlib import Path


REVISION = "f82046ba5aabbbb427dbfd38a254d26bff08b533"
SOURCE = (
    "https://raw.githubusercontent.com/google-research/google-research/"
    f"{REVISION}/mbpp/mbpp.jsonl"
)
SOURCE_SHA256 = "ccf64ceae9c5403bf50a044cb6d505bfd2a2963ee58338ba268fd65beab92a9f"


class UnsupportedTest(ValueError):
    pass


def literal(node: ast.expr):
    try:
        value = ast.literal_eval(node)
        restored = json.loads(json.dumps(value, allow_nan=False))
    except (ValueError, TypeError, SyntaxError) as exc:
        raise UnsupportedTest("non-JSON literal") from exc
    if value != restored:
        raise UnsupportedTest("JSON conversion changes Python value types")
    return restored


def parse_test(source: str) -> tuple[str, dict]:
    try:
        statements = ast.parse(source).body
    except SyntaxError as exc:
        raise UnsupportedTest("invalid assertion syntax") from exc
    if len(statements) != 1 or not isinstance(statements[0], ast.Assert):
        raise UnsupportedTest("requires one assertion")
    comparison = statements[0].test
    if not (
        isinstance(comparison, ast.Compare)
        and len(comparison.ops) == 1
        and isinstance(comparison.ops[0], ast.Eq)
        and isinstance(comparison.left, ast.Call)
        and isinstance(comparison.left.func, ast.Name)
    ):
        raise UnsupportedTest("requires direct function-call equality")
    call = comparison.left
    kwargs = {}
    for keyword in call.keywords:
        if keyword.arg is None or keyword.arg in kwargs:
            raise UnsupportedTest("expanded or duplicate keyword arguments")
        kwargs[keyword.arg] = literal(keyword.value)
    return call.func.id, {
        "args": [literal(argument) for argument in call.args],
        "kwargs": kwargs, "expected": literal(comparison.comparators[0]),
        "preserve_args": False,
    }


def select_tasks(rows: list[dict], count: int, seed: int) -> tuple[list[dict], dict]:
    if count <= 0:
        raise ValueError("Task count must be positive")
    eligible = []
    excluded = Counter()
    evaluation_count = 0
    for row in rows:
        if not 11 <= row["task_id"] <= 510:
            continue
        evaluation_count += 1
        if row["test_setup_code"].strip():
            excluded["requires test setup"] += 1
            continue
        if len(row["test_list"]) != 3:
            excluded["requires three original tests"] += 1
            continue
        try:
            tests = [parse_test(test) for test in row["test_list"]]
            names = {name for name, _ in tests}
            if len(names) != 1:
                raise UnsupportedTest("tests call different functions")
            name = tests[0][0]
            declarations = ast.parse(row["code"])
            functions = {
                node.name for node in declarations.body if isinstance(node, ast.FunctionDef)
            }
            if name not in functions:
                raise UnsupportedTest("assertions do not target a declared function")
            for node in ast.walk(declarations):
                if isinstance(node, ast.Import):
                    modules = [alias.name.split(".")[0] for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    if node.level or node.module is None:
                        raise UnsupportedTest("relative reference import")
                    modules = [node.module.split(".")[0]]
                else:
                    continue
                if any(module not in sys.stdlib_module_names for module in modules):
                    raise UnsupportedTest("third-party reference import")
        except UnsupportedTest as exc:
            excluded[str(exc)] += 1
            continue
        except SyntaxError:
            excluded["invalid reference declarations"] += 1
            continue
        cases = [test for _, test in tests]
        eligible.append({
            "id": f"mbpp-{row['task_id']}", "source_id": row["task_id"],
            "split": "heldout", "entry_point": name, "prompt": row["text"],
            "visible_tests": cases[:1], "hidden_tests": cases[1:],
        })
    eligible.sort(key=lambda task: task["source_id"])
    if count > len(eligible):
        raise ValueError(f"Requested {count} tasks, but only {len(eligible)} are supported")
    random.Random(seed).shuffle(eligible)
    selected = eligible[:count]
    return selected, {
        "evaluation_tasks": evaluation_count, "eligible_tasks": len(eligible),
        "excluded_tasks": dict(sorted(excluded.items())), "selection_seed": seed,
        "selected_ids": [task["source_id"] for task in selected],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Optional offline copy of the pinned source")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--count", type=int, default=30)
    parser.add_argument("--selection-seed", type=int, default=2026)
    args = parser.parse_args()
    metadata_path = args.output.with_suffix(".metadata.json")
    if args.output.exists() or metadata_path.exists():
        parser.error("Output or metadata already exists; choose a new output path")
    if args.count <= 0:
        parser.error("--count must be positive")
    if args.source is not None:
        raw = args.source.read_bytes()
    else:
        with urllib.request.urlopen(SOURCE, timeout=30) as response:
            raw = response.read(1024 * 1024 + 1)
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError("Benchmark source does not match the pinned SHA-256")
    rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    selected, metadata = select_tasks(rows, args.count, args.selection_seed)
    metadata.update({
        "source_url": SOURCE, "source_revision": REVISION, "source_sha256": SOURCE_SHA256,
        "attribution": "Mostly Basic Python Problems, Austin et al., 2021",
        "dataset_card": "https://huggingface.co/datasets/google-research-datasets/mbpp",
        "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "changes": (
            "Literal-call equality subset of IDs 11-510; first original test visible, "
            "two original tests withheld; challenge tests omitted; reference code omitted; "
            "JSON-compatible values and standard-library reference imports only."
        ),
    })
    exported = "".join(json.dumps(task) + "\n" for task in selected)
    metadata["tasks_sha256"] = hashlib.sha256(exported.encode("utf-8")).hexdigest()
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(exported)
    with metadata_path.open("x", encoding="utf-8") as output:
        json.dump(metadata, output, indent=2)
        output.write("\n")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
