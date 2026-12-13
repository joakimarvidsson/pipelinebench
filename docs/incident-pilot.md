# One overwritten label in 36 repair sessions

A training pipeline needed the most recent label available before a prediction date. One proposed repair sorted the releases newest first, but kept assigning every eligible row to the same key. The oldest release won. After a public example failed, the same author changed one condition to keep the first eligible row for each identifier.

That change passed the public, extended and independent cases. It was the only revision in the experiment.

[Explore results](https://joakimarvidsson.github.io/pipelinebench/incidents/) · [Task contract](../incidents/delayed_labels/problem.md) · [Sanitized run records](../leaderboard/incident-pilot.json)

## Results · 13 December 2026

| Workflow | First proposal | Final result | Proposals | Median generation | Median validation | Median peak KiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | 12/12 | 12/12 | 12 | 32.1 s | 50.0 s | 11,400 |
| Diagnostic | 12/12 | 12/12 | 12 | 43.5 s | 59.8 s | 11,400 |
| Retry | 11/12 | 12/12 | 13 | 44.8 s | 44.9 s | 11,408 |

All 36 initial sessions returned proposals within the 600-second allowance. There were no recorded generation outages, timeouts or missing conditions. One session returned a second proposal. All 37 initial public check results agreed with their repeats. No first proposal passed a visible example group and then failed the extra cases. This differs from the [deliberately incomplete controls](incidents.md), which were designed to do exactly that.

## What the tie means

The experimental unit is an incident. Each of twelve incidents was paired across three conditions. Only the retry condition had a first-proposal miss, so its first-pass difference against direct was −8.3 percentage points, with zero wins and one loss. Conservative paired 95% bounds ran from −42.7 to +30.5 points. The final differences were zero with bounds of −30.6 to +30.6 points. The [calculation](../leaderboard/incidents.py) bounds both discordant proportions before subtracting. This designed panel is small and related failures may be correlated.

The revision shows how a visible failure can help an author catch a specific bug. It cannot establish a general retry advantage. The diagnostic and retry conditions received identical hints before the first proposal. Their initial difference occurred before any feedback. All three conditions finished at the ceiling. Repeating these tasks does not add independent incidents.

## Protocol and disclosure

- PipelineBench v0.4.0 at 601cafd and [Agentic Data Engineer 1101f3a](https://github.com/joakimarvidsson/agentic-data-engineer/blob/1101f3a/reports/incident-exchange.md). Frozen protocol SHA-256 `b1b61599c7334d6c27f18f34efe367980ee43e408316a671e7f1e27656fce57e`.
- Codex CLI 0.147.0 with the subscription default model and medium reasoning. Exact model build was not returned. Thirty-six distinct fresh sessions received one request each. Shell, multi-agent, web and plugin tools were disabled. Author directories were temporary and outside the checkout. Only public problem text, the source pair, manifest, examples and any assigned hints were provided. No cross-task session sharing.
- Diagnostic hints named the input fields and policy calls and suggested tracing boundary cases. Only the retry arm could revise, up to twice, after public failure. The author saw a pass/fail notice and retained its existing context. A public pass stopped further attempts.
- Each submitted source pair was hashed, checked against the two-file manifest and run against visible cases. All candidates were sealed before the evaluator introduced the extended and unpublished groups. One offline container per case received only the candidate and input. Expected answers remained on the host. Source and case hashes, attempt order, session identities, time budgets and cached score records were verified before export.
- Generation seconds sum CLI calls per condition, including startup. Validation seconds sum public and full evaluation time across its proposals, including Docker startup. Peak memory is the maximum reported child process RSS in full scoring. The CLI reported 881,541 input plus output tokens across 37 calls including cached context. This is not a billing measure. Monetary cost was unavailable.
- The task statements and published extensions were in a public repository. Prior exposure cannot be ruled out. The independent inputs, raw event streams and session identifiers remain private. The downloadable records reproduce the tables, not the unpublished inputs or exact model outputs.

## Rebuild the report

Run `uv run --locked python leaderboard/build.py` in the repository root. Open `leaderboard/_site/incidents/index.html` or serve the output directory locally. The [earlier v0.3 comparison](pilot.md) uses different cases and tools and remains separate.
