# Close account balances once per trading day

Nonempty transactions are [account, day, delta]. Days are integers and may repeat. Using
DuckDB emit one [account,day,cumulative balance] per observed account-day ordered by
account then day. Start each account at zero.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
