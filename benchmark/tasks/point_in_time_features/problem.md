# Reconstruct features as known at prediction time

A sensor warehouse stores observations as [sensor, event_time, available_time, value].
Timestamps are integer hours and (sensor, event_time, available_time) is unique.
For each [sensor, prediction_time] query return the sum over the preceding 24 hours,
including the lower boundary and excluding prediction time. An observation becomes
visible at available_time (inclusive). For each event_time count only the latest
visible revision. Return one number per query in input order, using zero for no matches.

Edit only `starter/pipeline.py`. Keep the JSON command-line interface and the
`transform(data)` function. Read `seed_data/example.json` for a sample input.
Run `python -m pytest tests` for the public check. Evaluation uses further inputs.
