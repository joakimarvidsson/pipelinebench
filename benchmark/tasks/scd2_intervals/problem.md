# Rebuild effective intervals after historical corrections

Input is an unordered list of [start, revision, plan] for one account with integer times.
Pick the highest revision per start (ties identical), then merge consecutive equal plans.
A null plan starts an inactive gap. Return active intervals [start,end,plan] in
chronological order with exclusive end and null for an open interval.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
