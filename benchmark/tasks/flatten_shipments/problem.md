# Normalize absent and nested shipment items

Shipments have an id and optional items. Each item has sku and optional qty. Emit [id,
zero-based item position, sku, quantity] in input order. Omitted qty defaults to one.
Missing, null or empty items emit a single [id,null,null,0] row. Preserve duplicate SKUs.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
