import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from code_repair import Generation, docker_check, main, solve
from prepare_mbpp import UnsupportedTest, parse_test, select_tasks


class FakeEngine:
    def __init__(self):
        self.prompts = []
        self.seeds = []

    def encode(self, prompt):
        return list(range(10))

    def generate(self, prompt, max_new_tokens, seed):
        self.prompts.append(prompt)
        self.seeds.append(seed)
        return Generation(f"def f(): return {len(self.prompts)}", min(5, max_new_tokens))


class RepairTest(unittest.TestCase):
    def setUp(self):
        self.task = {
            "id": "test", "entry_point": "f", "prompt": "Return one.",
            "visible_tests": [{"args": [], "expected": 1}],
            "hidden_tests": [{"args": ["HIDDEN_SENTINEL"], "expected": 9}],
        }

    def test_budget_counts_inputs_and_outputs_and_never_calls_without_room(self):
        engine = FakeEngine()
        check = lambda *args: {"passed": 0, "total": 1, "details": []}
        result = solve(self.task, engine, check, "baseline", 20, 8, 3, 7)
        self.assertEqual(len(engine.prompts), 1)
        self.assertEqual(result["tokens_used"], 15)
        result = solve(self.task, engine, check, "baseline", 10, 8, 3, 7)
        self.assertEqual(result["status"], "budget_exhausted")
        self.assertEqual(result["tokens_used"], 0)

        class OverBudgetEngine(FakeEngine):
            def generate(self, prompt, max_new_tokens, seed):
                return Generation("def f(): return 1", max_new_tokens + 1)

        with self.assertRaisesRegex(ValueError, "output-token budget"):
            solve(self.task, OverBudgetEngine(), check, "baseline", 20, 8, 3, 7)

    def test_feedback_uses_visible_failures_without_hidden_test_leakage(self):
        check = lambda *args: {"passed": 0, "total": 1,
                              "details": [{"error": "VISIBLE_FAILURE"}]}
        engine = FakeEngine()
        solve(self.task, engine, check, "feedback", 40, 8, 2, 7)
        self.assertNotIn("Previous code", engine.prompts[0])
        self.assertIn("algorithm plan in Python comments", engine.prompts[0])
        self.assertIn("VISIBLE_FAILURE", engine.prompts[1])
        self.assertNotIn("HIDDEN_SENTINEL", "\n".join(engine.prompts))
        baseline = FakeEngine()
        solve(self.task, baseline, check, "baseline", 40, 8, 2, 7)
        self.assertEqual(baseline.prompts[0], baseline.prompts[1])
        self.assertNotIn("algorithm plan in Python comments", baseline.prompts[0])
        self.assertEqual(baseline.seeds, [7, 8])

    def test_both_policies_state_the_scored_argument_preservation_rule(self):
        check = lambda *args: {"passed": 1, "total": 1, "details": []}
        for policy in ("baseline", "feedback"):
            preserved, mutable = FakeEngine(), FakeEngine()
            solve(self.task, preserved, check, policy, 40, 8, 1, 7)
            self.assertIn("Do not modify the input arguments", preserved.prompts[0])
            opt_out = {**self.task, "hidden_tests": [
                {**test, "preserve_args": False} for test in self.task["hidden_tests"]
            ], "visible_tests": [
                {**test, "preserve_args": False} for test in self.task["visible_tests"]
            ]}
            solve(opt_out, mutable, check, policy, 40, 8, 1, 7)
            self.assertIn("may modify its input arguments", mutable.prompts[0])
            self.assertNotIn("Do not modify", mutable.prompts[0])

    def test_selection_does_not_replace_a_better_candidate_or_query_hidden_tests(self):
        calls = []
        verdicts = iter([{"passed": 1, "total": 2}, {"passed": 0, "total": 2}])

        def check(code, name, tests):
            calls.append(tests)
            return next(verdicts)

        self.task["visible_tests"].append({"args": [2], "expected": 1})
        result = solve(self.task, FakeEngine(), check, "feedback", 40, 8, 2, 7)
        self.assertEqual(result["selected_code"], result["attempts"][0]["code"])
        self.assertTrue(all(tests is self.task["visible_tests"] for tests in calls))

    def test_cli_checks_with_inspected_image_id_instead_of_mutable_tag(self):
        image_id = "sha256:" + "1" * 64

        def check(code, name, tests, image, timeout):
            self.assertEqual(image, image_id)
            return {"passed": len(tests), "total": len(tests)}

        with tempfile.TemporaryDirectory() as directory:
            task_path = Path(directory) / "tasks.jsonl"
            task_path.write_text(json.dumps({**self.task, "split": "heldout"}) + "\n",
                                 encoding="utf-8")
            output = Path(directory) / "results.jsonl"
            argv = [
                "code_repair", "--model-path", "unused", "--model-revision", "test",
                "--tasks", str(task_path), "--split", "heldout",
                "--output", str(output), "--image", "changing-tag:latest",
                "--policy", "baseline",
            ]
            inspected = subprocess.CompletedProcess(
                [], 0, stdout=json.dumps([{"Id": image_id}]).encode(),
            )
            with (
                patch("sys.argv", argv),
                patch("code_repair.subprocess.run", return_value=inspected),
                patch("code_repair.PhiEngine", return_value=FakeEngine()),
                patch("code_repair.docker_check", side_effect=check) as checker,
                patch("code_repair.importlib.metadata.version", return_value="test"),
                patch("builtins.print"),
            ):
                main()
            self.assertEqual(checker.call_count, 2)
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(result["configuration"]["image_id"], image_id)

    @unittest.skipUnless(os.environ.get("PHI_RUN_DOCKER_TESTS") == "1",
                         "Set PHI_RUN_DOCKER_TESTS=1 for the real Linux sandbox")
    def test_sandbox_verdict_and_cleanup_paths(self):
        cases = [
            ("def f(x): return x + 1", {"args": [1], "expected": 2}, 10, 1, None),
            ("def f(x): raise ValueError()", {
                "args": [1], "expected_error": "ValueError",
            }, 10, 1, None),
            ("def f(x):\n while True: pass", {"args": [1], "expected": 2},
             2, 0, "execution timeout"),
            ("import sys; sys.exit(2)", {"args": [1], "expected": 2},
             10, 0, "execution exited 2"),
            ("import sys; sys.exit(0)", {"args": [1], "expected": 2},
             10, 0, "execution produced no verdict"),
            ('def f(x):\n print("x"*65535)\n return 2',
             {"args": [1], "expected": 2}, 10, 1, None),
            ('def f(x):\n print("x"*65536)\n return 2',
             {"args": [1], "expected": 2}, 10, 0, None),
            ("def f(x):\n x.append(2)\n return 2",
             {"args": [[1]], "expected": 2}, 10, 0, None),
            ("def f(x):\n x.append(2)\n return 2",
             {"args": [[1]], "expected": 2, "preserve_args": False}, 10, 1, None),
            ("def f(x):\n x[0] = 1.0\n return 2",
             {"args": [[1]], "expected": 2}, 10, 0, None),
            ("def f(x):\n x['k'] = True\n raise ValueError()",
             {"args": [{"k": 1}], "expected_error": "ValueError"}, 10, 0, None),
            ("def f(x):\n x[0] = 1.0\n return 2",
             {"args": [[1]], "expected": 2, "preserve_args": False}, 10, 1, None),
        ]
        created_ids = []
        original_run = subprocess.run

        def tracked_run(command, **kwargs):
            result = original_run(command, **kwargs)
            if command[:2] == ["docker", "create"]:
                created_ids.append(result.stdout.strip())
            return result

        with patch("code_repair.subprocess.run", side_effect=tracked_run):
            for code, test, timeout, passed, error in cases:
                with self.subTest(code=code):
                    result = docker_check(code, "f", [test], "python:3.12-slim", timeout)
                    self.assertEqual(result["passed"], passed)
                    if error is not None:
                        self.assertEqual(result["error"], error)
        self.assertEqual(len(created_ids), len(cases))
        for container_id in created_ids:
            result = original_run(
                ["docker", "inspect", container_id], capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("no such object", result.stderr.lower())


class BenchmarkAdapterTest(unittest.TestCase):
    def test_literal_call_conversion_preserves_values_and_rejects_type_changes(self):
        name, case = parse_test('assert f([1, -2], n=3) == {"v": [1, 2]}')
        self.assertEqual(name, "f")
        self.assertEqual(case["args"], [[1, -2]])
        self.assertEqual(case["kwargs"], {"n": 3})
        self.assertEqual(case["expected"], {"v": [1, 2]})
        for source in (
            "assert f((1, 2)) == [1, 2]",
            "assert f([1]) == (1,)",
            "assert f(x) == 1",
            "assert f(1) > 0",
        ):
            with self.subTest(source=source), self.assertRaises(UnsupportedTest):
                parse_test(source)

    def test_selection_is_reproducible_and_does_not_export_reference_code(self):
        rows = [{
            "task_id": task_id, "text": "Return n.", "test_setup_code": "",
            "code": "def f(n): return GOLD_CODE_SENTINEL",
            "test_list": ["assert f(1) == 1", "assert f(2) == 2", "assert f(3) == 3"],
        } for task_id in [1, *range(11, 21)]]
        selected, metadata = select_tasks(rows, 4, 2026)
        repeated, _ = select_tasks(list(reversed(rows)), 4, 2026)
        self.assertEqual(selected, repeated)
        self.assertEqual(metadata["evaluation_tasks"], 10)
        self.assertEqual(metadata["eligible_tasks"], 10)
        self.assertNotIn("GOLD_CODE_SENTINEL", json.dumps(selected))
        self.assertTrue(all(len(task["visible_tests"]) == 1 for task in selected))
        self.assertTrue(all(len(task["hidden_tests"]) == 2 for task in selected))
        with self.assertRaisesRegex(ValueError, "only 10"):
            select_tasks(rows, 11, 2026)


if __name__ == "__main__":
    unittest.main()
