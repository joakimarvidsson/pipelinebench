# Investigation track · Night close

The first development case starts with operator symptoms and a passing preview. A repair author has to discover what went wrong in a four-module repository. A fix that restores the statement can still leave the risk process above its memory budget.

## Hand off a clean copy

Use a new directory outside the checkout. Give the author only the handoff directory, never the repository or the evaluator. Ask for the repaired modules and a short, separate explanation of the underlying failures.

```sh
export HANDOFF="$(mktemp -d)"
cp -R investigations/close/starter "$HANDOFF/service"
cp investigations/close/{symptoms.md,sample.json,preview.json} "$HANDOFF/"
(cd "$HANDOFF/service" && python -B pipeline.py < ../sample.json)
```

## Evaluate a submission

Run from the repository root with Python 3.13 or 3.14, uv and Docker. Build the existing locked evaluator image once.

```sh
uv sync --locked
docker build -t pipelinebench:0.3 .
uv run pipelinebench investigate "$HANDOFF/service" --seed 41
uv run pipelinebench investigate investigations/close/reference --seed 41
```

Use the JSON `passed` flag for the result. Infrastructure errors interrupt evaluation. The image tag identifies the runtime shared with the incident scorer. This exercise has a separate task directory and CLI. It contributes no rows to the earlier studies.

## What counts

The host creates eight inputs and checks the outputs against independently computed invariants. Each case runs in its own offline container. The candidate receives no answers or scoring code. The scorer enforces the manifest and 128,000-byte combined limit. Each process has eight seconds. The 32 MiB child RSS ceiling is a grading threshold, distinct from the outer container limit. Record the image ID, host architecture, seed and case digest for repeat runs. Interpreter footprints can vary.

The fixed preview is intentionally easy. The additional cases exercise checkpoint overlap, missing positions, conflicting duplicates, exact cents, consolidation across owners, source units and five million compressed positions. To reproduce the incomplete controls, copy only `reference/posting.py` or only `reference/forecast.py` into separate clean copies of the starter. Neither should pass. The scorer and fixture design are public, so even an undisclosed seed cannot guarantee novelty. Use this as a development diagnostic, not a confidential provider comparison.
