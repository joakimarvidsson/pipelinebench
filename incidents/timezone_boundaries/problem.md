# Rebuild local business days across offset transitions

Event times are signed UTC minutes since the Unix epoch. Events are
[UTC minute, signed cents]. Compute local minutes by adding the offset
in minutes. Begin with initial_offset. Each [UTC minute, new offset] in
changes takes effect at that exact minute until the next change. Changes
can be unordered but have unique times.

A business day starts at cutoff minutes after local midnight. Day zero
starts on local 1970-01-01 at cutoff. Group by signed business day number
and return [day, event count, net cents] sorted numerically. Count every
event, even when a backward clock change repeats the same local minute.
Include observed zero totals and omit days with no events.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
