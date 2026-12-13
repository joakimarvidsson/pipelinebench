# Reproduce the matched pilot

From the repository root run `uv run --locked python leaderboard/build.py`. Serve `leaderboard/_site` locally with `python -m http.server -d leaderboard/_site 8000 --bind 127.0.0.1`. The original pilot uses only its frozen records. The build produces a paired Markdown summary and downloadable JSON and CSV alongside the interactive page.

## Submitting additional results

Open a pull request with a data-only file under `leaderboard/community/<agent>-<date>.json`. Use the array format emitted by `pipelinebench evaluate-suite`. Include the benchmark commit, task and version, category and difficulty, agent and version, model if known, prompt digest, permitted tools, trial and retry counts, evaluation mode, pack digest where relevant, visible and combined pass flags, generation and evaluation seconds, failure classification, UTC timestamp and any observed resource usage. Leave unknown measurements null. Supply a separate protocol note with generation limits and a description of available context. Remove identifying paths, logs, tokens and source data. Never submit unpublished cases.

Community results stay separate from the frozen paired pilot. Maintainers review provenance, matched conditions and sanitized fields before publishing a new comparison. The Pages workflow builds the pilot from reviewed data on main. It does not execute submitted repairs. Community claims are informal until independently reproduced.

## Separate incident study

The same command builds `_site/incidents/` only if a reviewed `incident-pilot.json` is present. Start with an empty output directory for publication. The v0.3 summary and downloads are independent of this page. The incident page is static and includes every result without JavaScript. Filters change only the detailed view. Both downloads contain the full panel.

Supply exactly one row per incident and workflow. Use the twelve v0.4 incident slugs and modes `direct`, `diagnostic`, `retry`. The fields below are required.

- `task`, `mode`, `attempts` (integer 1–3, exactly one outside retry).
- `visible` (both first-proposal public runs passed), `extended`, `independent` (first proposal), `first_pass` (all three checks), `eventual_pass` (at least one fully successful proposal). These five fields are booleans.
- `generation_seconds` and `validation_seconds` (nonnegative times), `peak_kib` and `tokens` (nonnegative integers or null).

Retain raw prompts, logs, sources and private fixtures separately. An incomplete or interrupted panel cannot produce a matched leaderboard. Report availability separately. Each row of paired comparisons uses exact binomial bounds on the two discordant counts, with simultaneous coverage of at least 95% for their difference under independent sampling. Across-row multiplicity is unadjusted.
