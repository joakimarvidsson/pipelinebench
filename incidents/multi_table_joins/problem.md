# Reconcile order and credit events without join fan-out

Orders are unique [order id, customer] pairs. Items and credits are
separate streams of [order id, event id, nonnegative integer cents].
Event ids are scoped to one order and one stream. Identical replays count
once and the same id never conflicts in its scope. Ignore orphan events.

Return [customer, order count, net cents] sorted by customer, including
orders without items and orders without credits. Net equals summed items
minus summed credits. Credits may exceed the value of the order.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
