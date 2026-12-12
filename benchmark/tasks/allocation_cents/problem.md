# Reconcile discount allocations to the cent

Allocate signed integer cents among [id, positive integer weight] entries, each id a
unique string. Work with absolute cents. Floor each exact share and award residual cents
one each by largest fractional remainder, breaking ties alphabetically by id. Restore the
sign. Return [id, cents] in input order. At least one entry. Integers may exceed 2^53.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
