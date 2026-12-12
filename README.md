# PipelineBench

**Can a coding agent repair a data pipeline when the next batch looks different?**

[![CI](https://github.com/joakimarvidsson/pipelinebench/actions/workflows/ci.yml/badge.svg)](https://github.com/joakimarvidsson/pipelinebench/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.13%20%7C%203.14-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Eight offline tasks cover ingestion, change data capture, SQL and ML. The three new
tasks have a second set of inputs for evaluation. A patch can pass the visible
example and still resurrect a deleted account or leak a future correction into training.

[Terminal walkthrough](docs/demo.md) · [Protocol](docs/architecture.md) · [Historical runs](docs/baselines.md)

```mermaid
flowchart LR
    T[Task pack] --> W[Clean workspace]
    W --> A[Agent repair]
    A --> E[Evaluate submission]
    T -->|Additional cases for split tasks| E
    E --> R[JSON results]
    R --> L[Markdown leaderboard]
```

## What the extra tests catch

| Submission | Pack | Public checks | Full evaluation |
| --- | --- | ---: | ---: |
| Broken starters | v0.2, all tasks | 0/8 | — |
| Deliberately incomplete repairs | v0.2, three new tasks | 3/3 | 0/3 |
| Reference repairs | v0.2, three new tasks | 3/3 | 3/3 |
| Codex, one attempt each | v0.1 | 5/5 | — |
| Cursor Agent, one attempt each | v0.1 | 5/5 | — |

The first three rows test the harness. The last two are historical smoke runs with
different tasks. These numbers cannot establish model rankings. Reproduce the split
controls with `uv run pytest tests/test_split.py`.

## Quickstart

```bash
git clone https://github.com/joakimarvidsson/pipelinebench.git
cd pipelinebench
uv sync --locked
uv run pipelinebench --version
uv run pipelinebench list-tasks
uv run pipelinebench run-task broken_csv_ingestion --workspace .workspaces/broken_csv_ingestion
uv run pipelinebench evaluate broken_csv_ingestion --submission .workspaces/broken_csv_ingestion
```

The starter task should fail before an agent fixes it. That failure is the benchmark prompt, not a
setup error.

## Why this exists

AI coding agents are increasingly evaluated on general software tasks, but data engineering work has
its own failure modes: schema drift, CDC ordering, SQL join regressions, data quality contracts,
time-series leakage, and reproducible outputs. PipelineBench gives teams a concrete way to test those
skills locally without cloud accounts, paid APIs, or private data.

## What PipelineBench measures

- Can an agent understand a broken data or ML pipeline from tests and task context?
- Can it preserve data contracts while handling messy inputs?
- Can it avoid silent data loss, leakage, duplicate records, and nondeterministic outputs?
- Can it produce a passing, reproducible local result under realistic constraints?

## How tasks work

Each task lives under `benchmark/tasks/<task_id>/`:

```text
problem.md
task.yaml
seed_data/
starter/
tests/
solution_notes.md
```

`solution_notes.md` is maintainer-only and is not copied into agent workspaces by default.

## How to compare agents

1. Prepare a task workspace.
2. Open that workspace in the agent tool.
3. Give the agent `problem.md` and ask it to make `python -m pytest tests` pass.
4. Evaluate the resulting workspace.
5. Save result JSON.
6. Generate a leaderboard.

```bash
uv run pipelinebench run-task broken_csv_ingestion --workspace .workspaces/broken_csv_ingestion
uv run pipelinebench evaluate broken_csv_ingestion --submission .workspaces/broken_csv_ingestion
uv run pipelinebench leaderboard --results .workspaces/broken_csv_ingestion/.pipelinebench-result.json
```

Do not report starter failures as successful benchmark results.

## Run a Task

```bash
uv run pipelinebench run-task broken_csv_ingestion --workspace .workspaces/broken_csv_ingestion
```

This creates a clean local workspace containing `problem.md`, `task.yaml`, `seed_data/`, `starter/`,
and `tests/`. Maintainer-only notes are excluded.

## Evaluate an Agent

After an agent edits the workspace:

```bash
uv run pipelinebench evaluate broken_csv_ingestion --submission .workspaces/broken_csv_ingestion
```

For the three new tasks, `evaluate` copies only the submitted `starter/` into
a fresh workspace with canonical examples and additional tests. These cases are
public in the repository and excluded from the initial workspace. Give an agent
only its workspace. The original five tasks still run the submission's tests
in place, so review changes to their tests before reporting scores.

Optionally pass `--metadata attempt.json` to attach a self-reported `attempt`
object. Example (illustrative values):

```json
{"model":"example","agent_version":"example-1","retries":0,"elapsed_seconds":48,"cost_usd":0.15}
```

Omit unknown fields. The existing `duration_seconds` measures validation alone.
The command writes `.pipelinebench-result.json` by default inside the submission workspace.

## Generate a Leaderboard

This example measures the untouched starters. For repaired tasks, concatenate the JSON arrays from individual `evaluate` runs and pass the resulting array to `leaderboard`.

```bash
uv run pipelinebench run-suite --workspace .workspaces/suite --output results/pipelinebench-results.json
uv run pipelinebench leaderboard --results results/pipelinebench-results.json --output-prefix results/leaderboard
```

The leaderboard command writes readable Markdown and machine-readable JSON.

## Baseline Results

Informal Codex and Cursor Agent smoke baselines are available in
[docs/baselines.md](docs/baselines.md), with public artifacts under
[examples/results](examples/results). They record single local runs against the v0.1.0 public tests
and are not a formal hosted leaderboard.

## Supported agent workflows

PipelineBench does not automate proprietary tools. It prepares local workspaces that can be
opened manually in:

- Claude Code
- Codex
- Cursor
- Antigravity
- OpenCode
- local OpenAI-compatible agent runners
- Ollama/Qwen/Kimi-style local model workflows

See [docs/agent-runners.md](docs/agent-runners.md).

## Benchmark tasks

| Task | Category | Difficulty | Focus |
| --- | --- | --- | --- |
| `broken_csv_ingestion` | ingestion | easy | messy CSV normalization and Parquet output |
| `schema_drift_parquet` | ingestion | medium | schema evolution and stable output contracts |
| `cdc_dedup_scd1` | cdc | medium | CDC deduplication and SCD1 current state |
| `feature_leakage_timeseries` | ml | medium | time-safe feature generation and validation split |
| `duckdb_sql_regression` | sql | medium | DuckDB join cardinality and revenue reconciliation |
| `late_arriving_cdc` | cdc | hard | replay across checkpoints and tombstones |
| `point_in_time_features` | ml | hard | late revisions and feature availability |
| `silent_unit_drift` | ingestion | hard | mixed amount units, precision and quarantine |

## CLI

```bash
pipelinebench --version
pipelinebench list-tasks
pipelinebench run-task TASK_ID --workspace PATH
pipelinebench evaluate TASK_ID --submission PATH
pipelinebench run-suite --workspace PATH
pipelinebench leaderboard --results PATH
pipelinebench new-task TASK_ID
```

## Contributing new tasks

Start with:

```bash
uv run pipelinebench new-task my_pipeline_failure
```

Then add realistic seed data, intentionally broken starter code, clear tests, and maintainer notes.
See [docs/task-authoring.md](docs/task-authoring.md).

## Security / sandboxing note

PipelineBench is local and offline by default, but it is not a security sandbox. Validation
commands execute on your machine in the selected workspace. Review third-party tasks before running
them and use your own OS/container isolation if you need stronger boundaries.

## License

MIT. See [LICENSE](LICENSE).
