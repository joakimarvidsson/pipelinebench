# Show HN draft — PipelineBench

**Title:** Show HN: PipelineBench – can your AI agent fix a broken data pipeline?

**Body:**

PipelineBench is a local, offline-first benchmark for evaluating AI coding agents on realistic data-engineering failures (schema drift, CDC dedup, time-series leakage, DuckDB join regressions, messy CSV ingestion).

Why another agent benchmark?
- SWE-bench-style evals skew toward general software. DE/ML pipeline failures are different: contracts, duplicates, leakage, nondeterminism.
- No cloud account, no paid API, no private data required for the starter suite.
- Agent-agnostic: prepare a workspace, open it in Claude Code / Codex / Cursor / local runners, then evaluate with pytest-backed checks and a Markdown/JSON leaderboard.

v0.1 ships five tasks. Roadmap targets 10–15 tasks (dbt, Spark, Great Expectations, medallion patterns).

```bash
git clone https://github.com/joakimarvidsson/pipelinebench.git
cd pipelinebench && uv sync
uv run pipelinebench list-tasks
uv run pipelinebench run-task broken_csv_ingestion --workspace .workspaces/demo
# open .workspaces/demo in your agent, then:
uv run pipelinebench evaluate broken_csv_ingestion --submission .workspaces/demo
```

MIT. Feedback and new tasks welcome — see CONTRIBUTING.md.
