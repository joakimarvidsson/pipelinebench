# Fence a stale writer after a retry acquires the lease

Events arrive unordered. Each is [tick, job, token, action, value].
Sort by tick, then process every "lease" before any "commit" in that tick.
Lease values are positive durations. A strictly higher token supersedes all
earlier leases of that job. A duplicate or older token never extends a lease,
even after expiry. Tokens are positive integers. A commit value is a string.
It is accepted only for the current token at ticks strictly before expiry.
The first valid commit permanently seals the job. Within one tick commits
for the same job and token never disagree. Return accepted [job, token, value]
rows in job order. A job with no valid commit has no output row.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
