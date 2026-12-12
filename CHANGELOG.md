# Changelog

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
