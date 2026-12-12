# Task Authoring

Create a task scaffold:

```bash
uv run pipelinebench new-task my_task_id
```

Each task must contain:

```text
problem.md
task.yaml
seed_data/
starter/
tests/
evaluation/
reference_solution/
incorrect_solution/
solution_notes.md
```

`task.yaml` is validated with Pydantic. Keep the id identical to the directory name.

```yaml
id: broken_csv_ingestion
title: Broken CSV ingestion
category: ingestion
difficulty: easy
skills:
  - csv
  - parquet
entrypoint: starter/pipeline.py
expected_outputs:
  - output/customers.parquet
time_budget_minutes: 20
allowed_files:
  - starter/**
  - seed_data/**
validation_command: python -m pytest tests
scoring:
  type: pytest
  pass_threshold: 1.0
```

Good tasks have:

- realistic broken starter code
- small, inspectable seed data
- clear public tests
- deterministic outputs
- maintainer notes that explain the intended fix

Do not include private data, secrets, external credentials, or required network access.

## Split evaluation

Use [late_arriving_cdc](../benchmark/tasks/late_arriving_cdc) as a template.
Keep all submitted code under `starter/`. Put a small example in `seed_data/`
and test it through the CLI in `tests/`. Add new tests under `evaluation/`
using distinct module names and additional input cases. These run only during
`evaluate`. Describe every rule in the public problem statement.

Provide a correct `reference_solution/pipeline.py` and a plausible
`incorrect_solution/pipeline.py` that passes the public example. Extend
`tests/test_split.py` and the discovery assertion in `tests/test_harness.py`.
Verify the starter fails, the incomplete repair fails only in full evaluation,
and the reference succeeds. Run `uv run ruff check .` and `uv run pytest`.
