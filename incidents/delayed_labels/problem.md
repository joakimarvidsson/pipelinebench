# Rebuild training sets at historical prediction cutoffs

Revisions are [id, observation day, target window end day, release day,
label]. Times are integer days and the gap is nonnegative. Each id has a
fixed observation day, strictly before its window end, and distinct release
days. Releases may precede the window end. The window end may change across
revisions. Each query is an integer prediction day D.

First choose the latest release strictly BEFORE D per id. Then require
window end + gap strictly before D, and omit null labels (withdrawals).
Do not fall back if a new revision is ineligible. Return one list of
[id, label] pairs sorted by id per query, preserving query order.

## Run the repair

From the working directory run `python pipeline.py`. Read one JSON value from
standard input and write one JSON value to standard output. Only `pipeline.py`
and `policy.py` are editable. Use the Python standard library. The examples
in `public.json` pair an input with its expected output. Each invocation starts
fresh. Preserve string identifiers exactly unless the contract specifies otherwise.
