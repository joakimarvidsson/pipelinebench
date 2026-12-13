# Changelog

## 0.4.0

- Add a separate incident track with 12 two-file repairs and 24 partial implementations.
- Compare outputs outside candidate containers and start each input in fresh storage.
- Preserve the 36-task suite, its CLI and the historical leaderboard.

## 0.3.1

- Refuse nonempty or linked workspaces. Match prompt and trial metadata in paired comparisons.

## 0.3.0

- Expand to 36 tasks with a second test set and negative controls for each.
- Evaluate submitted Python in a bounded Docker container by default. Build the image before upgrading.
- Add batch scoring, optional external cases, matched comparisons and Wilson intervals.

## 0.2.0

- Add three split-evaluation tasks for late CDC events, revised observations and mixed billing units.
- Restore canonical fixtures at evaluation time for these tasks and verify positive and negative controls.
- Support optional agent metadata on `evaluate` while retaining the original default JSON shape.
- Fix draft validation lint failures and pin the CI interpreter to each matrix entry.

## 0.1.0 - 2026-06-10

- Add the initial PipelineBench harness and CLI.
- Add five local benchmark tasks for data and ML pipeline failures.
- Add workspace preparation, validation result JSON, and leaderboard generation.
- Add public launch documentation, task authoring guidance, and CI.
- Add focused launch-readiness tests for CLI smoke paths, workspace contents, result artifacts, and
  leaderboard files.
- Add a maintainer-only reference solution validation path for `broken_csv_ingestion`.
