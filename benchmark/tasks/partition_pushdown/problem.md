# Prune nonmatching parquet page reads

Input pages contain lo, hi (inclusive integer statistics, both null when unknown) and
values, a list of integers. Sum values in [start,stop). Only access values for pages whose
statistics overlap the requested interval, or pages with unknown statistics. Access each
selected values field once at most. Empty ranges read nothing. Page metadata are cheap.
The evaluator instruments field access.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
