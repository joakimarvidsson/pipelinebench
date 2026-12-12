# Respect terminal task outcomes

One job receives an ordered log of ok, transient or fatal statuses. Stop on ok, fatal or a
positive max_attempts cap, whichever happens first. Return [attempts consumed, state].
State is ok or fatal for those outcomes even at the cap, exhausted after transient at the
cap, otherwise pending.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
