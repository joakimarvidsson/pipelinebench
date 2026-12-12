# Preserve zero readings from sensors

An instrument emits integers, nulls and text. Trim text and parse signed base-ten
integers. Treat null, blank text and NA as missing. Emit one number or null per input in
order. All other inputs are valid integer readings.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
