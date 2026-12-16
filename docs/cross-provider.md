# Can AI coding agents reliably repair data pipelines?

[Interactive results](https://joakimarvidsson.github.io/pipelinebench/cross-provider/) · [Trial data](../leaderboard/cross-provider.csv) · [Frozen tasks](https://github.com/joakimarvidsson/pipelinebench/tree/v0.3.0/benchmark/tasks)

In December 2026 we ran three fresh sessions per tool on each of 36 PipelineBench v0.3.0 tasks. Of 322 initial proposals that passed visible examples, five failed additional checks. The two proposals that failed visible examples both improved after feedback.

| CLI configuration | Visible first pass | Combined first pass | Combined final pass |
| --- | ---: | ---: | ---: |
| Claude Code · Haiku 5.5 | 108/108 | 108/108 | 108/108 |
| Codex · default backend | 106/108 | 103/108 | 105/108 |
| Cursor · Grok 4.7 Medium | 108/108 | 106/108 | 106/108 |

## What the examples missed

Codex missed two bounded top-k trials and one sorted range join. Cursor missed two silent unit drift trials. The same tasks succeeded on other repetitions. A single successful demonstration can therefore conceal inconsistent repairs. The two successful Codex revisions involved Parquet schema drift and slowly changing dimension intervals.

Only visible failures triggered another proposal. This design cannot tell us whether feedback on the five other failures would have helped. For a production review, check resource bounds and unit contracts separately before accepting a repair.

## Protocol and limits

Each session received the same task-specific prompt, starter, visible tests and public sample data. Tools were disabled. We allowed three proposals within ten minutes, then evaluated sealed proposals in isolated Docker containers against combined public and withheld checks. No trial timed out. The CSV counts 326 eligible proposals across 324 trials. Six Claude sessions received invalid failure notices during a Docker outage. We rescored the original answers, which passed, and excluded 12 subsequent responses. They still consumed usage.

The [dashboard methods](https://joakimarvidsson.github.io/pipelinebench/cross-provider/) document CLI changes and recovered submissions. Cursor used three builds across 1, 51 and 56 trials respectively in chronological order. The exact Codex backend was unavailable. We ran configurations at different times. Public tasks may have been seen before. High pass rates and only 36 distinct tasks limit conclusions about other workloads or relative model quality.

## Reproduce the analysis

From the repository root run `uv run --locked python leaderboard/build.py` and open `leaderboard/_site/cross-provider/index.html`. The build validates the complete panel and computes paired differences by resampling whole tasks with their repetitions together (10,000 draws, seed 42). The CSV supports independent analysis of reported outcomes. Private fixtures and provider logs are excluded, so the download alone cannot reproduce scoring or model generation.
