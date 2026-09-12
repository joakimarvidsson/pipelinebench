# LinkedIn launch draft

**PipelineBench is public:** an open, local benchmark for whether AI coding agents can fix realistic data-engineering failures — schema drift, CDC dedup, time-series leakage, DuckDB regressions, messy CSV ingestion.

Why I built it: general coding benchmarks under-represent DE/ML pipeline failure modes. Hiring managers and agent builders need a reproducible, offline way to score that skill.

```bash
git clone https://github.com/joakimarvidsson/pipelinebench.git
cd pipelinebench && uv sync
uv run pipelinebench list-tasks
```

MIT · feedback and new tasks welcome.

Also pinned:
- repo-radar — local-first multi-repo inventory
- aws-ndis-data-pipeline — Terraform/S3/Spark portfolio demo on open data
