# Publish only a complete partition generation

The expected list contains unique partition names. Deliveries contain
[partition, generation, digest, row count]. Ignore unexpected partitions.
Each partition independently selects its greatest generation. Duplicate
deliveries at that generation must agree on digest AND nonnegative count.
A zero count is a legitimate empty partition. Disagreements and negative
counts at older generations are irrelevant. No fallback to older generations.

Return null if any expected partition is missing, conflicted or invalid.
Otherwise return [total row count, selected deliveries in expected order].
For no expected partitions return [0, []].

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
