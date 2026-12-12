# Replay late changes across checkpoints

Resume a key-value store from a checkpoint. Input contains a state object and a list of
event batches. Each event is [key, version, offset, value]. Each state entry maps a key
to [version, offset, value]. For each batch emit a complete checkpoint, including unchanged
keys. Use the greatest numeric (version, offset) per key across all history. Equal pairs
are exact replays. Preserve null tombstones to prevent stale data from resurrecting a key.
Empty batches still emit a checkpoint. Return the list of independent checkpoints.

Edit only `starter/pipeline.py`. Keep the JSON command-line interface and the
`transform(data)` function. Read `seed_data/example.json` for a sample input.
Run `python -m pytest tests` for the public check. Evaluation uses further inputs.
