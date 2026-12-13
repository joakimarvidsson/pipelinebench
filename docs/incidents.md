# Multi-file repair incidents

The 36 original tasks and their leaderboard remain separate. This track asks whether a change in a policy module still works when the pipeline composes it with ordering, replay or recovery logic.

## Run a control

From the repository root, start Docker and run the commands below. The image tag identifies the existing locked evaluator environment. The host CLI supplies the v0.4 scoring protocol.

```sh
uv sync --locked
docker build -t pipelinebench:0.3 .
uv run pipelinebench doctor
uv run pipelinebench incident checkpoint_corruption incidents/checkpoint_corruption/partial1
uv run pipelinebench incident checkpoint_corruption incidents/checkpoint_corruption/reference
uv run pipelinebench incident-controls
```

Expect the partial repair to pass visible examples and fail the extended group. The reference passes both. Read the JSON field `passed` for candidate outcomes. An interrupted evaluator raises an error instead of awarding credit. The complete control run starts many short-lived containers.

## What the author sees

Give each author a fresh copy of the starter files, manifest, problem and public examples. Only the two source files named in the manifest can be submitted. The combined size limit is 128,000 bytes. Run `python -B pipeline.py` with one JSON input on standard input. Emit a single JSON value on standard output. The comparison is order-sensitive for arrays, ignores object key order and distinguishes numbers, booleans and strings. Duplicate keys, non-finite numbers, errors and oversized responses fail.

The evaluator copies only declared source into a read-only mount. Each input runs in a new non-root, offline Docker container. Expected values, test logic and other cases stay on the host. Each program has eight seconds, with a 90-second overall evaluation limit including startup. Peak KiB is the child process high-water RSS reported inside the Linux worker. Elapsed time includes container startup. Use reviewed code only. This is a local research harness.

## Evidence and limits

[Control results](incident-controls.json) contain checks, elapsed time, peak RSS and hashes for 48 implementations. All 12 references passed and all 12 starters failed visible examples. Each of the 24 partial implementations passed the visible group and failed both the published extensions and separate unpublished cases. These measure test discrimination. No model ranking follows from author-written controls.

The public run uses two groups. Maintainers can pass `--pack /outside/repository` with a separate JSON array of input and expected pairs per task, named after its slug. Never send that directory to an author or CI. The combined digest in the published record includes the unpublished group and will differ for public runs. Report visible and independent results separately, including failed attempts and interruptions.

## Catalog

- [Reconcile compaction and the published totals separately](../incidents/aggregate_reconciliation/problem.md)
- [Detect historical conflicts before applying a backfill](../incidents/backfill_conflicts/problem.md)
- [Recover a replay boundary after torn checkpoint writes](../incidents/checkpoint_corruption/problem.md)
- [Rebuild training sets at historical prediction cutoffs](../incidents/delayed_labels/problem.md)
- [Resolve chained account migrations at transaction time](../incidents/identity_changes/problem.md)
- [Keep deletion fences across empty and reordered batches](../incidents/late_tombstones/problem.md)
- [Reconcile order and credit events without join fan-out](../incidents/multi_table_joins/problem.md)
- [Publish only a complete partition generation](../incidents/partition_publication/problem.md)
- [Fence a stale writer after a retry acquires the lease](../incidents/retry_races/problem.md)
- [Route mixed telemetry versions without silent coercion](../incidents/schema_versions/problem.md)
- [Plan deterministic work assignment after a partition split](../incidents/skewed_partitions/problem.md)
- [Rebuild local business days across offset transitions](../incidents/timezone_boundaries/problem.md)
