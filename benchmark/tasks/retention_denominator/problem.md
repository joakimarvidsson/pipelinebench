# Measure next-period retention by signup cohort

Use DuckDB with nonempty rows [user, signup_month, activity_month]. Signup is fixed per
user, months are integer indices and null activity means no event. Return [signup_month,
unique signups, unique users active in the following month] ordered by signup. Ignore
repeated activity.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
