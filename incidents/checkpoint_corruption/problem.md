# Recover a replay boundary after torn checkpoint writes

A crash left several manifests. The authoritative log is an ordered array
of partition digests. Repeated digests represent distinct offsets. A manifest
is [generation, recorded prefix], with a positive integer generation. A
generation is usable only if every manifest for that generation agrees and
the entire recorded list equals an exact prefix of the log. An empty prefix
is valid. A later generation can intentionally rewind to a shorter prefix.

Return [highest usable generation, unread log suffix]. If none qualify,
use generation 0 with the full log. Never reorder or deduplicate the suffix.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
