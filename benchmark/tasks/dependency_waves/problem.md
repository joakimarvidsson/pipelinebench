# Schedule independent jobs and identify blocked jobs

Given a mapping of jobs to prerequisite names, emit an object with waves and blocked. Each
wave is a sorted list of all remaining jobs ready at the start of that wave. Missing
prerequisites are never satisfied. Put cycles and all other unscheduled jobs into a sorted
blocked array. Never repeat a job.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
