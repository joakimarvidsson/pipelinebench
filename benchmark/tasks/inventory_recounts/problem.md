# Reconcile transfers across warehouse counts

A van leaves West with four units at 10. East counts its stock at 9 and West
counts at 11. West's count already reflects the transfer. East's count doesn't,
so only East needs an adjustment. The pipeline currently moves all four units
on both sides and can also post the same transfer twice.

Fix `transform(data)` in `starter/pipeline.py` for one product. The input has
two fields.

- `counts` maps each warehouse name to `[count_time, quantity]`. These physical
  counts are authoritative and include all activity through the count time.
- `batches` lists deliveries of transfer records. Each record is
  `[transfer_id, revision, transfer_time, source, destination, units]`.
  IDs are strings. Times, revisions and quantities are integers. The two
  warehouses are distinct and both appear in `counts`.

After each batch, use the highest numeric revision of each transfer ID seen
so far, regardless of arrival order or transfer time. Equal revisions are
exact retries. A revision replaces the whole transfer, including its route
and time. Zero units cancels it until a higher revision arrives.

Starting from the physical counts, subtract units at the source only when
the transfer time is strictly later than its count. Add units at the
destination using its own cutoff. Keep zero and negative balances.

Return one independent map of all warehouse balances per batch, including
empty batches. Corrections affect the current and future maps only. With no
batches return `[]`. Preserve the CLI that reads `seed_data/example.json` and
writes `output/result.json`. Run `python -m pytest tests` for the public check.
