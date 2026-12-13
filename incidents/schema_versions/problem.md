# Route mixed telemetry versions without silent coercion

A feed contains a list of objects. The field v must be integer 1 or
2. Version 1 requires a nonempty string id and integer millis. Version 2
requires a nonempty string key and integer micros. Any secondary identifier
or secondary duration field, when present, must have the right type and
agree exactly after unit conversion (1 millisecond = 1000 microseconds).
Do not infer required fields from aliases. Durations must be nonnegative.
Booleans and floats are not integers. Ignore unrelated fields.

Return [accepted, rejected]. Accepted rows are [identifier, microseconds] in
input order, retaining duplicates. Rejected rows are [zero-based index, reason]
in input order. Choose the first applicable reason: "version" for unsupported
or missing version, "shape" for missing required fields or invalid types,
empty strings or negative durations, "conflict" for disagreeing aliases.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
