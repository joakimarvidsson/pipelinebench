# Resolve chained account migrations at transaction time

An alias is [source, destination, start day, end day]. Intervals include
the start and exclude the end. A null end means indefinitely active.
For each [account, day] event follow all active mappings at that same day
until no mapping remains. Duplicate active mappings to the same destination
count once. If a visited node maps to more than one distinct destination or
a cycle occurs, return null for that event. Invalid paths elsewhere do not
affect it. Return one final account string or null per event in input order.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
