# Balance journal batches per currency

Postings arrive as [posting_id, batch, currency, signed_cents]. Exact retries repeat the
same posting ID. Return [batch,currency,imbalance] for nonzero totals only, ordered by
batch and currency. Currency amounts cannot cancel one another.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
