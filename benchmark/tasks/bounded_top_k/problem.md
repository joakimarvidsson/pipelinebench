# Rank a stream with bounded auxiliary storage

From a one-pass scores iterable of signed integers, return the largest k values in
descending order, retaining ties. k is nonnegative and may exceed input length. Use O(k)
auxiliary memory. For k=5, additional traced Python allocations must stay below 1 MiB when
processing a 100,000-value generator.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
