# Architecture

PipelineBench v0.3 has four layers:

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

Freeze the repository commit and build the evaluator with `docker build -t pipelinebench:0.3 .`. The image uses existing locked Python dependencies. To refresh its input after a lock change run `uv export --locked --no-emit-project --no-hashes --no-annotate --no-header > evaluator.txt`.

Each agent receives a fresh workspace. Retain the task id, prompt, version, attempt number and submitted file privately in `.agent-runs/<agent>/<trial>/<task>/`. Include only `starter/pipeline.py` and optional `attempt.json` when packaging a trial. Keep session logs, local paths, credentials, caches and generated files out of public results. Inspect source and metadata before sharing.

```sh
uv run pipelinebench evaluate-suite .agent-runs/A/1 a.json A
uv run pipelinebench evaluate-suite .agent-runs/B/1 b.json B
uv run pipelinebench report a.json
uv run pipelinebench compare a.json b.json
```

Use a new output path per trial. The suite scores only supplied tasks. Review coverage before interpreting a partial file. Compare matching prompts, versions, allowed tools and time budgets. The paired summary rejects mismatched task sets, commits and pack digests. Report attempts separately and include timeouts. Wilson intervals describe uncertainty across tasks and do not account for shared failure mechanisms.

## Separation and limits

The visible pass runs canonical examples only. A second fresh container adds the public evaluation cases. An optional `--pack /absolute/external/path` adds a maintainer-owned `<task>/test_private.py` for each task after submission. Pack format 1 hashes sorted task names and file digests. Never expose the pack to the repair agent, repository or CI. A digest identifies the check set but cannot reproduce unpublished cases.

The non-root evaluator has no external network, one CPU, 1 GiB memory, 64 processes, 120 seconds per stage and disposable output and temporary mounts. Only the fresh task is mounted, read-only. Standard streams are discarded. Host-side generation is separate. Tests and candidate code share a Python process, so inspect successful diffs for fixture-specific logic or test interference. This is a research harness for reviewed submissions, not a public code execution service.

Run `PB_DOCKER=1 uv run pytest tests/test_study.py` with a local cgroup v2 Docker engine to check actual limits. Keep Docker unavailable errors separate from candidate failures. The historical single-task JSON remains readable. The suite writes a separate compact record per task, with nulls for unreported measurements.
