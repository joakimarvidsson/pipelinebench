# PipelineBench

**Can a coding agent repair a data pipeline when the next batch looks different?**

[![CI](https://github.com/joakimarvidsson/pipelinebench/actions/workflows/ci.yml/badge.svg)](https://github.com/joakimarvidsson/pipelinebench/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.13%20%7C%203.14-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**[324 repair trials](https://joakimarvidsson.github.io/pipelinebench/cross-provider/)** · [Download the data](leaderboard/cross-provider.csv) · [Study design and findings](docs/cross-provider.md)

Five initial repairs passed the visible examples and failed additional checks. Those failures never triggered feedback, so all five survived the retry policy.

**Two tracks.** [12 multi-file incidents](docs/incidents.md) use a separate host scorer. The original 36 tasks remain available with their historical results.

[Try Night close](investigations/README.md) · A separate development exercise starts with an operator report and a passing preview. Diagnose the fault across four modules.

[36-condition incident study](docs/incident-pilot.md) · [Interactive paired results](https://joakimarvidsson.github.io/pipelinebench/incidents/)

37 tasks across eight categories test whether repairs survive new inputs. Each task ships with a broken pipeline, a plausible incomplete repair, a reference solution and additional checks. A patch can pass the visible example and still resurrect deleted accounts or leak future corrections into training.

[Terminal walkthrough](docs/demo.md) · [Protocol](docs/architecture.md) · [Agent runs](docs/baselines.md)

[Matched pilot and limitations](docs/pilot.md) · [Interactive leaderboard](https://joakimarvidsson.github.io/pipelinebench/)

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
docker build -t pipelinebench:0.3 .
uv run pipelinebench doctor
uv run pipelinebench validate-tasks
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
evaluation/
reference_solution/
incorrect_solution/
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

The default evaluator takes only a regular `starter/pipeline.py` file, restores canonical inputs and tests and runs them in Docker. Keep the full checkout outside the agent workspace. See the [protocol](docs/architecture.md) for paired evaluations with an unpublished pack.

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
| [`allocation_cents`](benchmark/tasks/allocation_cents/problem.md) | quality | hard | Reconcile discount allocations to the cent |
| [`atomic_snapshot`](benchmark/tasks/atomic_snapshot/problem.md) | orchestration | medium | Publish only complete sealed snapshots |
| [`bounded_top_k`](benchmark/tasks/bounded_top_k/problem.md) | performance | medium | Rank a stream with bounded auxiliary storage |
| [`broken_csv_ingestion`](benchmark/tasks/broken_csv_ingestion/problem.md) | ingestion | easy | Broken CSV ingestion |
| [`business_day_offsets`](benchmark/tasks/business_day_offsets/problem.md) | contracts | easy | Bucket transactions by a local trading day |
| [`cdc_dedup_scd1`](benchmark/tasks/cdc_dedup_scd1/problem.md) | cdc | medium | CDC deduplication for SCD1 current state |
| [`daily_balance_peers`](benchmark/tasks/daily_balance_peers/problem.md) | sql | medium | Close account balances once per trading day |
| [`dependency_waves`](benchmark/tasks/dependency_waves/problem.md) | orchestration | medium | Schedule independent jobs and identify blocked jobs |
| [`duckdb_sql_regression`](benchmark/tasks/duckdb_sql_regression/problem.md) | sql | medium | DuckDB SQL revenue regression |
| [`effective_aliases`](benchmark/tasks/effective_aliases/problem.md) | contracts | medium | Resolve historical instrument codes |
| [`feature_leakage_timeseries`](benchmark/tasks/feature_leakage_timeseries/problem.md) | ml | medium | Time-series feature leakage |
| [`fenced_writers`](benchmark/tasks/fenced_writers/problem.md) | orchestration | hard | Reject stale writers after lease takeover |
| [`flatten_shipments`](benchmark/tasks/flatten_shipments/problem.md) | ingestion | medium | Normalize absent and nested shipment items |
| [`inventory_recounts`](benchmark/tasks/inventory_recounts/problem.md) | cdc | medium | Reconcile transfers across warehouse counts |
| [`key_collisions`](benchmark/tasks/key_collisions/problem.md) | quality | medium | Quarantine conflicting identity mappings |
| [`late_arriving_cdc`](benchmark/tasks/late_arriving_cdc/problem.md) | cdc | hard | Replay late changes across checkpoints |
| [`ledger_reconciliation`](benchmark/tasks/ledger_reconciliation/problem.md) | quality | medium | Balance journal batches per currency |
| [`lookup_scan_budget`](benchmark/tasks/lookup_scan_budget/problem.md) | performance | medium | Serve repeated SKU queries from one scan |
| [`manifest_gaps`](benchmark/tasks/manifest_gaps/problem.md) | quality | easy | Detect missing and empty partitions |
| [`null_sensor_codes`](benchmark/tasks/null_sensor_codes/problem.md) | ingestion | easy | Preserve zero readings from sensors |
| [`nullable_invoice_totals`](benchmark/tasks/nullable_invoice_totals/problem.md) | sql | easy | Retain invoices awaiting a first payment |
| [`offset_watermark`](benchmark/tasks/offset_watermark/problem.md) | cdc | hard | Commit only contiguous source offsets |
| [`ordered_target_means`](benchmark/tasks/ordered_target_means/problem.md) | ml | hard | Build strictly historical target encodings |
| [`partition_pushdown`](benchmark/tasks/partition_pushdown/problem.md) | performance | hard | Prune nonmatching parquet page reads |
| [`partner_identifiers`](benchmark/tasks/partner_identifiers/problem.md) | contracts | easy | Preserve opaque partner account identifiers |
| [`patch_stream`](benchmark/tasks/patch_stream/problem.md) | cdc | medium | Merge sparse changes without losing unchanged fields |
| [`point_in_time_features`](benchmark/tasks/point_in_time_features/problem.md) | ml | hard | Reconstruct features as known at prediction time |
| [`purged_panel_folds`](benchmark/tasks/purged_panel_folds/problem.md) | ml | hard | Purge immature targets and overlapping labels |
| [`quoted_supplier_rows`](benchmark/tasks/quoted_supplier_rows/problem.md) | ingestion | easy | Recover quoted supplier fields |
| [`retention_denominator`](benchmark/tasks/retention_denominator/problem.md) | sql | medium | Measure next-period retention by signup cohort |
| [`retry_budget`](benchmark/tasks/retry_budget/problem.md) | orchestration | easy | Respect terminal task outcomes |
| [`scd2_intervals`](benchmark/tasks/scd2_intervals/problem.md) | cdc | hard | Rebuild effective intervals after historical corrections |
| [`schema_drift_parquet`](benchmark/tasks/schema_drift_parquet/problem.md) | ingestion | medium | Schema drift in Parquet ingestion |
| [`session_islands`](benchmark/tasks/session_islands/problem.md) | sql | hard | Sessionize overlapping machine uptime |
| [`silent_unit_drift`](benchmark/tasks/silent_unit_drift/problem.md) | contracts | hard | Reconcile mixed currency units during migration |
| [`sorted_range_join`](benchmark/tasks/sorted_range_join/problem.md) | performance | hard | Merge sorted audit ranges without rescanning events |
| [`training_imputer`](benchmark/tasks/training_imputer/problem.md) | ml | medium | Fit a missing-value imputer on training rows |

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

Use only trusted task packs. The starter commands run repository code locally. The Docker evaluator limits submitted code but does not prevent it from inspecting fixtures inside the test process. Never place secrets in tests. Use `--trusted-local` only on code you have reviewed. See [execution boundaries](docs/architecture.md).

## License

MIT. See [LICENSE](LICENSE).
