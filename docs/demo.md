# Terminal walkthrough · historical v0.2 transcript

For v0.3, first run `uv sync --locked`, `docker build -t pipelinebench:0.3 .` and `uv run pipelinebench doctor`. Evaluation now runs in Docker. Use a fresh workspace for each run. Since v0.3.1 nonempty paths are refused. Output below is abbreviated from a local run.

```console
$ uv run pipelinebench run-task late_arriving_cdc -w .workspaces/cdc
FAIL late_arriving_cdc in 0.231s
Command: python -m pytest tests
Return code: 1
$ cp benchmark/tasks/late_arriving_cdc/reference_solution/pipeline.py .workspaces/cdc/starter/
$ uv run pipelinebench evaluate late_arriving_cdc -s .workspaces/cdc
PASS late_arriving_cdc in 0.253s
Command: python -m pytest tests
Return code: 0
Result JSON: .workspaces/cdc/.pipelinebench-result.json
```

The starter keeps the last row in arrival order, letting a stale update replace
a newer one. The reference carries the greatest version and offset into each
checkpoint, including deletions. To see a public pass fail evaluation, copy
`incorrect_solution/pipeline.py` instead. Its per-batch sorting loses history.

For a real agent run, substitute an independent repair for the copy step.
Supply only the workspace and [record the settings](architecture.md).
