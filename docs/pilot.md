# Can AI coding agents reliably repair data pipelines?

**Both tools passed all twelve tasks. The experiment found a ceiling on this sample.** It leaves open whether the tools can handle multi-file incidents, unclear contracts or production data. One provider request hit a quota before returning a repair. Counting availability separately matters for teams with a deadline.

[Interactive results](https://joakimarvidsson.github.io/pipelinebench/) · [Attempt records](../leaderboard/pilot.json) · [Protocol](architecture.md)

## Frozen conditions

We selected twelve tasks from the 36-task [v0.3.0 suite](https://github.com/joakimarvidsson/pipelinebench/releases/tag/v0.3.0) covering all eight categories. All use a single Python file and small JSON fixtures. This is a purposive sample. It omits the Parquet integrations. The task files were frozen at generation and the evaluator scored submissions at commit `aac9eeb65e74f14d7db38b7f07789066a09953b4`. Evaluation completed on 12 December 2026 UTC.

Each fresh CLI session received identical text per task, with no tool use requested, a 600-second generation limit and one submitted repair. Input began with the following instruction.

> Return only the complete replacement Python source for starter/pipeline.py, no markdown, no explanation. Do not use tools. Preserve its CLI.

Append the contents of `problem.md`, `starter/pipeline.py`, `seed_data/example.json`, then `tests/test_pipeline.py`. The instruction ends with a newline and each file starts with a newline, two hash marks, a space, its relative path and a newline. Each result includes the SHA-256 of that prompt. Only surrounding code fences and whitespace were stripped from replies.

Claude Code 2.1.300 reported `claude-haiku-5-5`. Codex CLI 0.147.0 used its default model and did not report the exact model in the captured result. Codex used a read-only session and Claude had an empty tool list. System context and token accounting differ. The response comparison excludes one Codex quota interruption on late-arriving CDC, retried after access returned without an earlier candidate. No task feedback was supplied. The measurements describe the first submitted solutions, not uninterrupted service reliability.

## Results

| Tool | Visible | Combined | Median generation | p95 generation |
| --- | ---: | ---: | ---: | ---: |
| Claude Code | 12/12 | 12/12 | 19.7 s | 42.8 s |
| Codex CLI | 12/12 | 12/12 | 19.6 s | 31.9 s |

Both 95% Wilson intervals span 75.8% to 100% if tasks are treated as independent. There are zero discordant pairs. Tail estimates here are the maximum of just twelve samples. CLI startup, scheduling and shared machine load can affect timing. We cannot rank the tools by accuracy or speed. Billing, retries after failed repairs and peak process memory were not measured.

## What does a passing example miss?

A CDC implementation that sorts each batch separately can still overwrite a tombstone with an older update in the next batch. A feature pipeline can accidentally use a correction published after prediction time. The incomplete controls expose those problems. Across all 36 tasks, all reference implementations passed the combined checks, all starters failed visible checks and all deliberately incomplete implementations failed the combined evaluation. These controls measure the tests, not agent performance.

The evaluator restores the original task, adds the submitted source, runs the examples and then adds published and unpublished tests in a separate container. Pack format 1 digest is `6f69f36464643f8ee283b09574e4e291b2528c24dc83b81b54e98200ad09430f`. Unpublished inputs stayed outside the repository. Public cases may have been seen before, and candidate code can inspect files during testing. This design cannot prove a lack of contamination.

Classify future failures by example failure, additional-case regression, timeout, resource exhaustion or infrastructure interruption. Keep incomplete service attempts in a separate availability count. The next useful test is longer stateful sequences and coordinated changes across several files, using new tasks untouched by this study. The remaining 24 tasks and repeated trials are outside these results.
