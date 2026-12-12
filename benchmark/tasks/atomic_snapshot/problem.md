# Publish only complete sealed snapshots

Start with a current integer snapshot ID. Each event [snapshot, part] stages a required
part for that ID. A null part seals an attempt. On seal, publish only if all required
parts for that ID arrived and its ID exceeds current. Discard that attempt’s staged parts
after every seal. Return current after each seal. Parts may repeat, interleave or be
unplanned.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
