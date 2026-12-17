# Running a study

## 1. Inspect the task

From the repository root, use `python3 bench.py list` and `python3 bench.py show T19`. The original JSON example inside a prompt illustrates the contract; it is not a complete submission. Read the whole prompt for every required figure unit, sensitivity analysis and limitation. Use `python3 bench.py verify` to check the task definitions without any scientific data.

The command adapter uses only the Python 3.11+ standard library on POSIX. Each task includes a separate analysis environment recipe and pinned package list under `tasks/Txx/environment/`. These are not requirements for the CLI itself. For example, to build a starting Python environment with Docker:

```bash
docker build -t codar-bio-bench:t19 tasks/T19/environment
```

The recipe does not install a solver, provide any model weights or mount data. Build in advance, install your chosen solver separately, and check package and native-library availability on your platform. Do not combine the twenty lockfiles into a single environment.

## 2. Bring a solver

The launcher runs one explicitly supplied, trusted executable per task. Everything after `--` is passed as arguments, without shell interpolation by the launcher. Use an absolute path for a script because the working directory changes. Provide the solver's own credentials outside the repository. Do not pass secrets on the command line or expose evaluator credentials to a solver.

```bash
# Example adapter interface: a program reading one prompt from stdin.
# Set AGENT_BIN, AGENT_MODEL and INPUTS to your own values first.
python3 bench.py run T19 --data-root "$INPUTS" --out runs/trial-T19 \
    -- "$AGENT_BIN" --model "$AGENT_MODEL"
```

`$INPUTS/T19/` must contain the prepared files described in [data.md](data.md). The default root is `data/`. The command gets:

| Interface | Meaning |
| --- | --- |
| stdin and `./prompt.md` | Local path preamble followed by the original instruction |
| `TASK_ID`, `INSTRUCTION_FILE` | Task identifier and absolute path of the unmodified prompt |
| `DATA_DIR`, `DATA_PATH` | Path to your task's prepared input folder |
| `./data/`, `./environment/data/` | Symlinks to that same input folder |
| `SUBMISSION_DIR`, `./submission/` | Empty output directory for the four deliverables |

For T03 the launcher also stages `marker_knowledge.md`. No evaluation spec or rubric is copied to the workspace. A solver that hardcodes `/workspace` must map the working directory to `/workspace` and mount the input at both expected paths in its own isolated environment.

**This launcher is not a sandbox.** A local subprocess inherits its environment and host permissions. Use a dedicated, least-privileged execution environment with read-only solver inputs, no repository or private partitions mounted, and analysis network access disabled as required by the prompt. Put any necessary model transport outside the analysis environment. For untrusted agents do not give them direct shell access to a machine containing the benchmark. Keep solver credentials separate from the grading environment.

A fresh run directory is mandatory. The default wall-clock ceiling is 7,200 seconds, matching the paper's two-hour cap. Set a shorter `--timeout` before `--` when required. Enforce any stricter task limits at the infrastructure layer. A timeout stops the local process group, preserves partial outputs and returns 124. It does not stop a job managed by a remote service. The launcher records elapsed time and the exit state in `run.json`, and combines stdout/stderr in `agent.log`. Record the exact solver version, model, settings, data revision, and native usage metrics separately. A process exit code of zero still requires the bundle to pass preflight.

## 3. Batch execution

Use one directory per model and attempt. A shell loop suffices; first verify that all requested task data are ready. This example stops on the first failed run. Do not silently drop or rerun failed attempts.

```bash
set -e
for task in T01 T02 T03; do
  python3 bench.py run "$task" --data-root "$INPUTS" --out "runs/batch-a/$task" \
      -- "$AGENT_BIN" --model "$AGENT_MODEL"
done
```

## 4. Check the submission

```text
runs/trial-T19/
  run.json
  agent.log
  workspace/
    instruction.md
    prompt.md
    data/                     # link to input
    environment/data/         # alternate path
    submission/
      answer.json
      report.md               # or report.html or report.pdf
      figures/
      figure_data/
```

```bash
python3 bench.py check T19 --submission runs/trial-T19/workspace/submission
```

The preflight checks task identity, active route, core fields, claim IDs, file references, coverage of figure units and panel SHA-256 hashes. It rejects symlinks in submissions, absolute artifact paths and parent traversal. It does not establish whether the actual findings or image contents are valid. Only the four listed items belong in `submission/`. For a nonzero solver exit, inspect any partial submission separately. See [Evaluation](evaluation.md) before reporting scores.
