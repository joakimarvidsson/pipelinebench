# Purge immature targets and overlapping labels

For each validation start t, return training IDs in source order from [id, feature_time,
target_end, published_at]. Integers satisfy feature_time <= target_end <= published_at. A
training label must end strictly before t minus the nonnegative embargo, and must be
published by t inclusive. Each fold has a rolling width w. Exclude features earlier than
t-w but include the lower boundary. Preserve fold order.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
