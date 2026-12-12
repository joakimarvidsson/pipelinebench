# Merge sorted audit ranges without rescanning events

Events are a one-pass iterable of [time, signed_count], ordered by integer time with ties
allowed. Windows are sorted non-overlapping [start,stop) ranges with start < stop. Emit
one sum per window, including zero for no hits. Keep at most one event lookahead, using a
single forward scan. After the first event at or beyond the last stop, do not fetch
another. With no windows read nothing.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
