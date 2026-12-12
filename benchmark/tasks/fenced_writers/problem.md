# Reject stale writers after lease takeover

Read [time, op, token, arg] in nondecreasing integer time. Tokens are positive. A claim
succeeds only after expiry and with a token strictly greater than any previously granted
token. The lease lasts arg positive ticks from time, excluding expiry. A write succeeds
only during its matching lease and once per global request ID arg, even after takeover.
Failed writes do not consume IDs. Return one boolean per event.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
