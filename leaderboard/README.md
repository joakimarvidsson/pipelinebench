# Reproduce the matched pilot

From the repository root run `uv run --locked python leaderboard/build.py`. Serve `leaderboard/_site` locally with `python -m http.server -d leaderboard/_site 8000 --bind 127.0.0.1`. The build reads the sanitized pilot file only. It produces a paired Markdown summary and downloadable JSON and CSV alongside the interactive page.

## Submitting additional results

Open a pull request with a data-only file under `leaderboard/community/<agent>-<date>.json`. Use the array format emitted by `pipelinebench evaluate-suite`. Include the benchmark commit, task and version, category and difficulty, agent and version, model if known, prompt digest, permitted tools, trial and retry counts, evaluation mode, pack digest where relevant, visible and combined pass flags, generation and evaluation seconds, failure classification, UTC timestamp and any observed resource usage. Leave unknown measurements null. Supply a separate protocol note with generation limits and a description of available context. Remove identifying paths, logs, tokens and source data. Never submit unpublished cases.

Community results stay separate from the frozen paired pilot. Maintainers review provenance, matched conditions and sanitized fields before publishing a new comparison. The Pages workflow builds the pilot from reviewed data on main. It does not execute submitted repairs. Community claims are informal until independently reproduced.
