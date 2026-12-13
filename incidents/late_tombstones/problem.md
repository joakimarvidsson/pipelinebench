# Keep deletion fences across empty and reordered batches

Rows are [key, version, value] with integer versions and string or null
values. Null deletes the key. The initial checkpoint has at most one row per
key and can include tombstones. Merge each batch in arrival order. Greatest
version wins, null wins a same-version tie, and nonnull ties agree. A newer
nonnull value can recreate a deleted key. The empty string is live.

Return [snapshots, final checkpoint]. Each batch, even an empty one, adds
a snapshot containing the current live [key, value] pairs sorted by key.
The final checkpoint includes all winning rows, including tombstones, in
key order. No batches means no snapshots.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
