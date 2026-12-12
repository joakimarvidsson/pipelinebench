# Architecture

PipelineBench v0.2 has four layers:

1. Task metadata and files under `benchmark/tasks/<task_id>/`.
2. A typed Python harness in `src/pipelinebench`.
3. A Typer/Rich CLI exposed as `pipelinebench`.
4. Local JSON and Markdown artifacts for result reporting.

The harness deliberately avoids cloud credentials, paid APIs, and proprietary agent automation. It
copies a task into a workspace, excludes maintainer-only notes, runs the validation command from the
workspace root, and records a serializable result.

## Modules

- `schema.py` defines Pydantic models for task metadata and validation results.
- `tasks.py` discovers and validates task definitions.
- `workspace.py` prepares local agent workspaces.
- `runner.py` executes validation commands and writes result JSON.
- `leaderboard.py` renders Markdown and JSON summaries.
- `adapters.py` documents manual agent workflows.
- `cli.py` wires the harness into a demoable command-line interface.

## Evaluation protocol

Give the agent a fresh task workspace without the repository. Set a fixed time and
retry budget, capture the exact model and tool version, and preserve failures.
For tasks containing `evaluation/`, the evaluator stages the submitted `starter/`
in a temporary copy of the original task. It adds evaluator tests under
`tests/evaluation`, runs both sets, records the original submission path and
discards the staged copy. This prevents accidental reliance on edited fixtures.
The tests are public, so prior exposure is possible. Run untrusted code in an
isolated environment. The temporary directory provides no security boundary.

For each agent, archive all results with the benchmark commit, prompt and run settings.
Report attempts separately and disclose missing usage measurements. Compare only
matching task sets, budgets and versions. Inspect diffs for fixture hardcoding.

## Non-goals in v0.2

- No confidential test bank.
- No remote execution.
- No unsafe isolation claims.
- No automated proprietary agent control.
- No public hosted leaderboard service.
