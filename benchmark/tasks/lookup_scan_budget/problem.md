# Serve repeated SKU queries from one scan

Prices are [SKU, price] pairs from a one-pass iterable. Return the latest price in arrival
order per requested SKU, with null for unseen SKUs. Preserve query order and repeats.
Evaluation may replace the JSON prices list with a single-use stream. Do not rescan the
feed.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
