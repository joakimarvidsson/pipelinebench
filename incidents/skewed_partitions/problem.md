# Plan deterministic work assignment after a partition split

Workers are numbered from zero to workers minus one. The count is
positive. Each [partition name, size] describes another fragment of that
partition. Sizes are nonnegative integer bytes. Aggregate by exact name
before planning. Preserve zero-byte partitions.

In descending total size, breaking ties by ascending name, assign each
whole partition to the worker with least total bytes so far. Break worker
ties by fewest assigned partitions and then by lowest index. Return one
[total bytes, assigned names in assignment order] pair per worker in worker
order. Include idle workers. No partition may be split.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
