# Detect historical conflicts before applying a backfill

The archive and proposed backfill both contain [key, version, cents].
A key must be quarantined if ANY version has disagreeing amounts, including
older versions and disagreements internal to one source. Identical repeats
are harmless. Combine both sources and return [sorted quarantined keys,
accepted rows sorted by key]. Emit exactly the highest numeric version of
each unquarantined key. Versions are positive integers. Preserve cents as
signed integers, including zero.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
