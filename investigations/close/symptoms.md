# Night close / operator handoff

The preview passed on Monday. After a restart, several balances no longer agreed with the last published statement. The risk panel also jumped when a second source joined. A larger delivery finished on the build machine but ran out of memory on the small worker.

Recover the service using only these four modules. Keep the existing JSON interface, use the Python standard library, and return one JSON document on stdout. No network or external storage. Make the smallest repairs you can justify. Include a short explanation for the reviewer outside the submission folder.

## Notes from the other teams

- Finance stores balances in integer cents. Source entries are signed decimal dollar strings with at most two decimal places. No currency conversion. Directory entries identify the group receiving each account balance. The same group may own many accounts. Accounts without directory entries retain their identifier, including those at zero.
- Operations retains only a committed snapshot and an overlapping window of the global event log. The snapshot includes every position through its offset. Deliveries can arrive in any order. Each new position identifies exactly one posting. Repeated observations of the same posting at the same position are allowed. Hold the entire close on an unresolved conflict or missing position. No partial publication. Empty deliveries are normal.
- The independent risk panel reports whole exposure units rounded down once, after aggregation. Each bucket contains a rate and a count of one-dollar positions. Feeds quote rates in percent or basis points. Up to five million positions are represented by a handful of buckets. The evaluation worker allows 32 MiB peak child RSS and eight seconds per input.
- A hold emits only {"state":"hold"}. A ready close returns state, offset, balances and exposure. The original snapshot is authoritative. No other history can be fetched.

Run `python -B pipeline.py < ../sample.json` inside the supplied service directory. The expected preview is in `preview.json`. Public samples are intentionally small.
