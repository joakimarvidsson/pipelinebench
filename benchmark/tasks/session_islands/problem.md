# Sessionize overlapping machine uptime

Use DuckDB to consolidate a nonempty list of [machine, start, stop] intervals with integer
start < stop. Merge touching or overlapping intervals transitively per machine. Handle
nested intervals and duplicate deliveries. Emit the same shape ordered by machine then
start.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
