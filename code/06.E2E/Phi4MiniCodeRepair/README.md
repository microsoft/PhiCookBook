# Budgeted coding repair with Phi-4-mini

Compare independent sampled candidates with execution-feedback repair using the
same local Phi model, sampling settings, input-plus-output token cap, and
visible-test execution cap. This is a small inference experiment, not a coding
leaderboard or a comparison with proprietary models.

## Setup

Use Python 3.12+ and a running Linux Docker daemon; 16 GB RAM is recommended.
From the repository root, install this example's requirements in an isolated
environment. These commands use PowerShell; on Linux/macOS use
`.venv/bin/python` and the corresponding path separators.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r code\06.E2E\Phi4MiniCodeRepair\requirements.txt
docker pull python:3.12-slim
```

Download the official CPU-int4 ONNX model with the pinned revision below.
Run this Python snippet in the same environment, from the repository root:

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="microsoft/Phi-4-mini-instruct-onnx",
    revision="fc04c8f93df696602fd9f300a30d1bf2e3081347",
    allow_patterns=["cpu_and_mobile/cpu-int4-rtn-block-32-acc-level-4/*"],
    local_dir="models/phi4-mini",
    max_workers=2,
)
```

The example uses ONNX Runtime GenAI directly, without executing downloaded
Python model code. CPU-int4 outputs can differ from the floating-point model.

## Compare policies

Start with the three development tasks:

```powershell
.\.venv\Scripts\python.exe code\06.E2E\Phi4MiniCodeRepair\code_repair.py `
  --model-path models\phi4-mini\cpu_and_mobile\cpu-int4-rtn-block-32-acc-level-4 `
  --model-revision fc04c8f93df696602fd9f300a30d1bf2e3081347 `
  --output phi-dev-seed7.jsonl
```

Freeze the prompt and budgets before evaluating the twelve held-out tasks.
Run the same command with `--split heldout` and a new output path. Repeat with
additional seeds specified through `--seed`; never tune against held-out
results. Output files are created exclusively and are not overwritten.

Task cases use `args` (and optionally `kwargs`) plus `expected`, or
`expected_error` naming the required exception class. Arguments must remain
unchanged unless a case explicitly sets `preserve_args` to `false`.

- **Baseline:** independently sample the original prompt again after a visible
  failure. This is not repeated deterministic greedy decoding.
- **Feedback:** request a short algorithm plan in Python comments before the
  implementation. After a visible failure, include the preceding code and its
  visible execution verdict when requesting a corrected replacement. This
  compares the complete plan-and-repair workflow, not feedback alone.
- Both stop early on a complete visible pass, or at the shared caps: **1,800
  input-plus-output tokens**, **four visible-test executions**, and **384 new
  tokens per generation**. Feedback prompts and generated planning comments
  count against the same token cap.
- Select the candidate passing the most visible tests; ties retain the earlier
  candidate. Hidden tests run only after selection and never guide the model.

Equal caps do **not** imply equal actual consumption. Report both task success
(all hidden tests passing) and the recorded token/execution usage and latency.
An early visible pass can still fail hidden tests; this workflow does not repair
errors it cannot observe.

The [task fixtures](./tasks.jsonl) are self-authored, small Python challenges
with deliberately explicit edge cases. They are held out from local prompt
development, not proven absent from model pretraining. Results must not be
presented as HumanEval, MBPP, LiveCodeBench, or general coding-model performance.

### Frozen fixture findings

With the pinned CPU-int4 model and ONNX Runtime GenAI 0.9.0, twelve unique
held-out tasks were evaluated at seeds 7, 17, and 29: 36 paired task-seed
observations, not 36 independent tasks. All 72 result rows passed completeness,
configuration, token-allocation, execution-cap, and visible-selection checks.

| Policy | All hidden tests pass | Mean tokens | Mean visible executions | Mean generation + visible-check seconds |
|---|---:|---:|---:|---:|
| Independent sampling | 12/36 (33.3%) | 1,322.7 | 3.36 | 106.3 |
| Plan and repair | 8/36 (22.2%) | 1,428.7 | 2.00 | 105.8 |

Per seed, baseline success was 6/12, 3/12, and 3/12; plan-and-repair success was
3/12, 2/12, and 3/12. Six pairs passed with both policies, six only with baseline,
two only with plan-and-repair, and 22 with neither.

**Plan-and-repair did not improve these fixture results under the matched
caps**, and consumed more tokens on average. These small self-authored fixtures
do not establish general coding performance. Timing is observational on a
shared host and excludes model loading and hidden evaluation; the small timing
difference is not evidence of a speed improvement.

### Optional public MBPP subset

The [benchmark adapter](./prepare_mbpp.py) exports thirty reproducibly sampled
tasks from the original MBPP evaluation IDs 11-510. It accepts direct
function-call equality assertions with JSON-compatible literal values and
standard-library reference imports; unsupported tasks are counted explicitly.
The reference implementation is parsed for declarations/imports, never executed
by the adapter and never included in model prompts.

```powershell
.\.venv\Scripts\python.exe code\06.E2E\Phi4MiniCodeRepair\prepare_mbpp.py `
  --output phi-mbpp30.jsonl --count 30 --selection-seed 2026
```

Then run the inference command with `--tasks phi-mbpp30.jsonl --split heldout`
and a new output filename. Both policies still use exactly the same inference
prompt rules and caps. Do not select tasks using model results.

This is **not standard MBPP pass@1**: only the first original test is visible,
the other two are withheld, challenge tests are omitted, and unsupported
Python value shapes are excluded before sampling. Reference programs may
mutate arguments, so these cases use `preserve_args=false`. Public benchmark
tasks may have appeared in model pretraining.

MBPP is *Mostly Basic Python Problems*, Austin et al. (2021), distributed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see its
[dataset card](https://huggingface.co/datasets/google-research-datasets/mbpp) and
[original evaluation protocol](https://github.com/google-research/google-research/tree/f82046ba5aabbbb427dbfd38a254d26bff08b533/mbpp).
The adapter pins the source revision and verifies its SHA-256. Keep the generated
`.metadata.json` sidecar with exported tasks: it records attribution, license,
modifications, selection IDs, excluded counts, and the task-file hash.

The frozen public-subset run selected 30 of 401 eligible evaluation tasks using
selection seed 2026, before model evaluation. Of 500 evaluation tasks, 94 changed
Python value types during JSON conversion, four had non-JSON literals, and one
required setup. All 90 selected reference cases passed isolated checks.

At model seeds 7, 17, and 29, all 180 result rows passed the same completeness
and accounting checks as the fixtures:

| Policy | All withheld tests pass | Mean tokens | Mean visible executions | Mean generation + visible-check seconds |
|---|---:|---:|---:|---:|
| Independent sampling | 34/90 (37.8%) | 789.3 | 2.88 | 63.9 |
| Plan and repair | 27/90 (30.0%) | 1,189.6 | 2.06 | 88.0 |

Per seed, baseline success was 12/30, 11/30, and 11/30; plan-and-repair success
was 11/30, 8/30, and 8/30. Among 90 paired task-seed observations, 23 passed with
both policies, 11 only with baseline, four only with plan-and-repair, and 52 with
neither. **The workflow did not improve this subset either**: it consumed more
tokens and had higher observed generation-plus-check latency.

Together, these studies cover 42 unique tasks with repeated seeds, not 126
independent tasks. Neither demonstrates a general model-quality improvement.
Do not tune this workflow using these held-out results and then report the same
tasks as a fresh evaluation.

The [frozen experiment source](https://github.com/yezhengli-Mr9/PhiCookBook/blob/a19ce0c7454cfda125df1b13002ddeacbe1358d0/code/06.E2E/Phi4MiniCodeRepair/code_repair.py)
is retained separately from the subsequent image-pinning fix. Its SHA-256 is
`9ef1b55dc419cccb2dee2ed7fc8671545033e1e6ea76d7c00149e5f320dc230c` with
Windows CRLF endings, or
`0d0bad1ccb2366352db5ee8bcf2fff6c2d60341822c0b9829dc8124f3cf98853` with
Git's normalized LF endings. The first follow-up changed only checker image
pinning, not prompting, sampling, budgets, or selection. Fixture runs recorded
the image ID at startup; public-subset runs explicitly passed the immutable image
ID.

### Rerun with the argument-preservation rule

A later change made the sandbox's argument-mutation check type-sensitive. It
also states the scored rule in both prompts: arguments must not be modified,
unless every test opts out with `preserve_args=false`. Because the prompts
changed, the frozen numbers above no longer describe the current source. The
same pinned model and runtime were rerun on a shared 8-vCPU Linux VM. Four runs
shared the CPU, so the seconds column is not comparable with the tables above.

| Task set | Policy | All hidden/withheld tests pass | Mean tokens | Mean visible executions | Mean generation + visible-check seconds |
|---|---|---:|---:|---:|---:|
| Fixtures, seeds 7/17/29 | Independent sampling | 11/36 (30.6%) | 1,475.5 | 3.33 | 306.8 |
| Fixtures, seeds 7/17/29 | Plan and repair | 6/36 (16.7%) | 1,525.3 | 1.97 | 286.9 |
| MBPP subset, seed 7 | Independent sampling | 10/30 (33.3%) | 921.1 | 3.13 | 149.5 |
| MBPP subset, seed 7 | Plan and repair | 5/30 (16.7%) | 1,254.4 | 1.93 | 193.7 |

On the fixtures, baseline success per seed was 2/12, 3/12, and 6/12;
plan-and-repair success was 1/12, 3/12, and 2/12. Among the fixture pairs, three
passed with both policies, eight only with baseline, three only with
plan-and-repair, and 22 with neither. On MBPP the corresponding counts were four,
six, one, and 19. All 132 rows completed with a selected candidate. The MBPP rerun
used the same 30-task file (SHA-256 `6ed40f18...`). Seeds 17 and 29 were not
rerun. The conclusion is unchanged: **plan-and-repair did not improve
either task set.**

Each JSONL record retains candidate code, visible and hidden verdicts, prompt
and output token counts, generation limits, seeds, and elapsed generation plus
visible-evaluation time. Configuration includes the declared model revision,
actual runtime version, task-file SHA-256, and Docker image ID.

Summarize a completed run without selecting candidates using hidden scores:

```python
import json
from pathlib import Path

rows = [
    json.loads(line)
    for line in Path("phi-heldout-seed7.jsonl").read_text().splitlines()
]
for policy in ("baseline", "feedback"):
    selected = [row for row in rows if row["policy"] == policy]
    if not selected:
        raise ValueError(f"No results for {policy}")
    successes = sum(row["hidden"]["passed"] == row["hidden"]["total"] for row in selected)
    tokens = sum(row["tokens_used"] for row in selected) / len(selected)
    executions = sum(row["visible_executions"] for row in selected) / len(selected)
    seconds = sum(
        attempt["elapsed_seconds"] for row in selected for attempt in row["attempts"]
    ) / len(selected)
    print(policy, f"{successes}/{len(selected)} tasks",
          f"{tokens:.1f} tokens, {executions:.2f} executions, {seconds:.1f}s per task")
```

## Execution boundaries

Generated code never executes on the host. Each evaluation creates its own
unprivileged Linux container with no network, host mounts, or capabilities,
read-only root filesystem, 256 MB RAM, one CPU, 32 processes, 16 MB temporary
storage, and a ten-second execution timeout. Output files are limited to 64 KB.
The container is removed in `finally`, including timeout paths. Docker and
runtime infrastructure errors fail the run rather than becoming passing scores.
The CLI resolves a pre-pulled image to its immutable ID before inference and
uses that ID for every container. Container creation never implicitly pulls an
image; missing images fail explicitly.

This is a bounded research sandbox, not a claim that Docker alone is sufficient
for adversarial public submissions. Do not use it to execute deliberately hostile
code on shared or production infrastructure.

## Validate the example

```powershell
Push-Location code\06.E2E\Phi4MiniCodeRepair
$env:PHI_RUN_DOCKER_TESTS = "1"
& ..\..\..\.venv\Scripts\python.exe -m unittest test_code_repair -v
Pop-Location
```

The focused tests cover token accounting, hidden-test isolation, candidate
selection, immutable checker-image use, safe benchmark conversion, and real sandbox
success/error/timeout/output-limit paths. Without
`PHI_RUN_DOCKER_TESTS=1`, the Docker integration case is skipped.
