"""Validate and summarize the frozen single-file 36 × 3 × 3 comparison."""

import csv
import random
from itertools import combinations, product
from pathlib import Path

LABELS = {
    "claude": "Claude Code · Haiku 5.5",
    "codex": "Codex CLI · default",
    "cursor": "Cursor · Grok 4.7 Medium",
}
# Frozen from v0.3.0 task.yaml files. Future tasks cannot change this panel.
TASKS = {
    "allocation_cents": ("quality", "hard"),
    "atomic_snapshot": ("orchestration", "medium"),
    "bounded_top_k": ("performance", "medium"),
    "broken_csv_ingestion": ("ingestion", "easy"),
    "business_day_offsets": ("contracts", "easy"),
    "cdc_dedup_scd1": ("cdc", "medium"),
    "daily_balance_peers": ("sql", "medium"),
    "dependency_waves": ("orchestration", "medium"),
    "duckdb_sql_regression": ("sql", "medium"),
    "effective_aliases": ("contracts", "medium"),
    "feature_leakage_timeseries": ("ml", "medium"),
    "fenced_writers": ("orchestration", "hard"),
    "flatten_shipments": ("ingestion", "medium"),
    "key_collisions": ("quality", "medium"),
    "late_arriving_cdc": ("cdc", "hard"),
    "ledger_reconciliation": ("quality", "medium"),
    "lookup_scan_budget": ("performance", "medium"),
    "manifest_gaps": ("quality", "easy"),
    "null_sensor_codes": ("ingestion", "easy"),
    "nullable_invoice_totals": ("sql", "easy"),
    "offset_watermark": ("cdc", "hard"),
    "ordered_target_means": ("ml", "hard"),
    "partition_pushdown": ("performance", "hard"),
    "partner_identifiers": ("contracts", "easy"),
    "patch_stream": ("cdc", "medium"),
    "point_in_time_features": ("ml", "hard"),
    "purged_panel_folds": ("ml", "hard"),
    "quoted_supplier_rows": ("ingestion", "easy"),
    "retention_denominator": ("sql", "medium"),
    "retry_budget": ("orchestration", "easy"),
    "scd2_intervals": ("cdc", "hard"),
    "schema_drift_parquet": ("ingestion", "medium"),
    "session_islands": ("sql", "hard"),
    "silent_unit_drift": ("contracts", "hard"),
    "sorted_range_join": ("performance", "hard"),
    "training_imputer": ("ml", "medium"),
}
COLUMNS = (
    "provider",
    "repetition",
    "task",
    "category",
    "difficulty",
    "eligible_attempts",
    "first_visible",
    "first_combined",
    "eventual_combined",
    "excluded_after_runtime_failure",
    "timeout",
)
BINARY = {"True": True, "False": False}
TRIALS = (1, 2, 3)
DRAWS = 10000
SEED = 42


def checked(raw):
    """Read only the published schema and validate the trial state machine."""
    row = dict(zip(COLUMNS, raw, strict=True))
    if row["provider"] not in LABELS or TASKS.get(row["task"]) != (
        row["category"],
        row["difficulty"],
    ):
        raise ValueError("Unexpected provider, task or manifest labels")
    for k in ("eligible_attempts", "excluded_after_runtime_failure", "repetition"):
        if row[k] not in ("0", "1", "2", "3"):
            raise ValueError("Invalid count")
        row[k] = int(row[k])
    n = row["eligible_attempts"]
    excluded = row["excluded_after_runtime_failure"]
    if row["repetition"] not in TRIALS or n + excluded > 3 or (excluded and not n):
        raise ValueError("Invalid repetition or proposal budget")
    for k in ("first_visible", "first_combined", "eventual_combined", "timeout"):
        if k.startswith("first_") and n == 0 and row[k] == "":
            row[k] = None
        elif row[k] in BINARY:
            row[k] = BINARY[row[k]]
        else:
            raise ValueError("Invalid outcome")
    visible, first, final, timeout = (
        row[k] for k in ("first_visible", "first_combined", "eventual_combined", "timeout")
    )
    if n == 0:
        if not timeout or final or visible or first:
            raise ValueError("A missing first proposal requires a timeout and no credit")
    elif (
        (first and not visible)
        or (visible and n != 1)
        or (n == 1 and first != final)
        or (timeout and (visible or final or n == 3))
        or (n == 1 and not visible and not timeout and not excluded)
    ):
        raise ValueError("Inconsistent retry or credit state")
    return row


def load(source):
    panel = {}
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if tuple(next(reader, ())) != COLUMNS:
            raise ValueError("Expected exactly the reviewed column names and order")
        for values in reader:
            row = checked(values)
            key = (row["task"], row["repetition"], row["provider"])
            if key in panel:
                raise ValueError("Duplicate task, repetition and provider")
            panel[key] = row
    if len(TASKS) != 36 or panel.keys() != set(product(TASKS, TRIALS, LABELS)):
        raise ValueError("Need 36 tasks × 3 repetitions × 3 providers")
    return panel


def paired(panel, left, right, metric):
    """One paired contrast per task. Retain each task's three repetitions together."""
    diffs = []
    for task in sorted(TASKS):
        diff = sum(
            int(bool(panel[task, i, left][metric])) - int(bool(panel[task, i, right][metric]))
            for i in TRIALS
        )
        diffs.append(diff)
    rng = random.Random(SEED)
    denominator = len(diffs) * len(TRIALS)
    samples = sorted(sum(rng.choices(diffs, k=len(diffs))) for _ in range(DRAWS))
    wins = sum(x > 0 for x in diffs)
    losses = sum(x < 0 for x in diffs)
    return (
        wins,
        losses,
        sum(diffs) / denominator,
        samples[249] / denominator,
        samples[9749] / denominator,
    )


def summary(panel, provider):
    rows = [r for r in panel.values() if r["provider"] == provider]
    counts = {
        k: sum(bool(r[k]) for r in rows)
        for k in ("first_combined", "eventual_combined", "first_visible", "timeout")
    }
    misses = counts["first_visible"] - counts["first_combined"]
    recovered = counts["eventual_combined"] - counts["first_combined"]
    retried = sum(r["eligible_attempts"] > 1 for r in rows)
    excluded = sum(r["excluded_after_runtime_failure"] for r in rows)
    proposals = sum(r["eligible_attempts"] for r in rows)
    return (
        f"<article><h2>{LABELS[provider]}</h2><strong>{counts['eventual_combined']}/108</strong>"
        f"<p>Final pass rate {counts['eventual_combined'] / 108:.1%}<br>"
        f"First pass {counts['first_combined']}/108 · Examples {counts['first_visible']}/108</p>"
        f"<p>Missed by examples {misses}<br>Retries in {retried} trials · {recovered} recovered<br>"
        f"Timeouts {counts['timeout']}</p><p>{proposals} eligible proposals<br>"
        f"{excluded} excluded after runtime failure</p></article>"
    )


def comparisons(panel):
    for a, b in combinations(LABELS, 2):
        for label, key in (("First", "first_combined"), ("Final", "eventual_combined")):
            wins, losses, d, lo, hi = paired(panel, a, b, key)
            yield (
                f"<tr><th scope='row'>{a.title()} − {b.title()}</th><td>{label}</td>"
                f"<td>{wins}</td><td>{losses}</td><td>{36 - wins - losses}</td>"
                f"<td>{d * 100:+.1f}</td><td>{lo * 100:+.1f} to {hi * 100:+.1f}</td></tr>"
            )


def detail(r):
    status = "first" if r["first_combined"] else "recovered" if r["eventual_combined"] else "failed"
    task = r["task"]
    labels = {True: "Pass", False: "Fail", None: "—"}
    gap = r["first_visible"] and not r["first_combined"]
    values = [
        r["provider"].title(),
        r["repetition"],
        r["category"],
        r["difficulty"],
        r["eligible_attempts"],
        labels[r["first_visible"]],
        labels[r["first_combined"]],
        labels[r["eventual_combined"]],
        "Yes" if r["timeout"] else "No",
        r["excluded_after_runtime_failure"],
    ]
    cells = "".join(f"<td>{x}</td>" for x in values)
    return (
        f'<tr data-task="{task}" data-provider="{r["provider"]}" data-category="{r["category"]}" '
        f'data-difficulty="{r["difficulty"]}" data-result="{status}" data-gap="{int(bool(gap))}" '
        f'data-timeout="{int(r["timeout"])}"><th scope="row">'
        f'<a href="https://github.com/joakimarvidsson/pipelinebench/blob/v0.3.0/'
        f'benchmark/tasks/{task}/problem.md">{task.replace("_", " ")}</a></th>{cells}</tr>'
    )


def build_cross_provider(source, out):
    panel = load(source)
    rows = [panel[k] for k in sorted(panel)]
    page = Path(__file__).with_name("cross-provider.html").read_text()
    for field in ("provider", "task", "category", "difficulty"):
        options = "".join(
            f'<option value="{v}">{v.replace("_", " ")}</option>'
            for v in sorted({r[field] for r in rows})
        )
        page = page.replace("{{" + field.upper() + "}}", options)
    inserts = {
        "SUMMARY": "".join(summary(panel, p) for p in LABELS),
        "PAIRS": "".join(comparisons(panel)),
        "DETAIL": "".join(map(detail, rows)),
        "EXCLUDED": str(sum(r["excluded_after_runtime_failure"] for r in rows)),
        "AFFECTED": str(sum(r["excluded_after_runtime_failure"] > 0 for r in rows)),
    }
    for key, value in inserts.items():
        page = page.replace("{{" + key + "}}", value)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    with (out / "results.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
