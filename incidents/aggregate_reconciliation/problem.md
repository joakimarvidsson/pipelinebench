# Reconcile compaction and the published totals separately

Raw and compact rows are [account, signed integer cents]. Duplicate rows
represent real events. Check that these two collections agree as multisets.
Independently rebuild [account, count, sum in cents] from the RAW rows.
The published rollup must match that rebuild with exactly one row per account
including zero totals. No stage has a meaningful order. Return an array of
failing stage names in this order: "compact", "published". Return [] on success.
A bad compact stage must never change the expected rollup.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
