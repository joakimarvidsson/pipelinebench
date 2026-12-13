"""Validate the 12 x 3 public incident panel and render a self-contained report."""

import csv
import json
import math
import re
from itertools import combinations
from pathlib import Path
from statistics import median

from pipelinebench.study import interval

HERE = Path(__file__).parent
MODES = ("direct", "diagnostic", "retry")
TASKS = frozenset(path.parent.name for path in (HERE.parent / "incidents").glob("*/manifest.json"))
FLAGS = ("visible", "first_pass", "eventual_pass", "extended", "independent")
FIELDS = (
    "task",
    "mode",
    "attempts",
    *FLAGS,
    "generation_seconds",
    "validation_seconds",
    "peak_kib",
    "tokens",
)


def validate(rows):
    """Refuse extra fields, incomplete panels and inconsistent credited outcomes."""
    if not isinstance(rows, list) or len(TASKS) != 12 or len(rows) != 36:
        raise ValueError("Expected twelve incidents with three workflows each")
    panel = {task: {} for task in sorted(TASKS)}
    for r in rows:
        if not isinstance(r, dict) or set(r) != set(FIELDS):
            raise ValueError("Unexpected public fields")
        task, mode = r["task"], r["mode"]
        if (
            not isinstance(task, str)
            or not re.fullmatch("[a-z0-9_]+", task)
            or task not in panel
            or mode not in MODES
        ):
            raise ValueError("Unknown task or mode")
        if mode in panel[task]:
            raise ValueError("Duplicate task and mode")
        if not all(type(r[k]) is bool for k in FLAGS):
            raise ValueError("Boolean checks required")
        attempts = r["attempts"]
        if type(attempts) is not int or not 1 <= attempts <= (3 if mode == "retry" else 1):
            raise ValueError("Invalid proposal count")
        if r["first_pass"] != (r["visible"] and r["extended"] and r["independent"]):
            raise ValueError("Inconsistent first result")
        if attempts > 1 and r["visible"]:
            raise ValueError("Only a failed public example permits a retry")
        if attempts == 1 and r["first_pass"] != r["eventual_pass"]:
            raise ValueError("Outcome changed without another attempt")
        for key in ("generation_seconds", "validation_seconds"):
            v = r[key]
            if type(v) not in (float, int) or not math.isfinite(v) or v < 0:
                raise ValueError("Invalid time")
        if r["generation_seconds"] > 600:
            raise ValueError("Generation exceeded the arm budget")
        for key in ("peak_kib", "tokens"):
            if r[key] is not None and (type(r[key]) is not int or r[key] < 0):
                raise ValueError("Invalid optional measurement")
        panel[task][mode] = r
    return panel


def _lower(k, n):
    """One-sided exact binomial lower confidence limit, alpha = .05 / 4."""
    if k == 0:
        return 0.0
    low, high = 0.0, 1.0
    for _ in range(60):
        p = (low + high) / 2
        tail = sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))
        if tail < 0.0125:
            low = p
        else:
            high = p
    return (low + high) / 2


def paired(panel, a, b, outcome):
    """Difference P(A-only) - P(B-only), with simultaneous bounds for both events."""
    n = len(panel)
    wins = sum(pair[a][outcome] and not pair[b][outcome] for pair in panel.values())
    losses = sum(pair[b][outcome] and not pair[a][outcome] for pair in panel.values())
    lower = _lower(wins, n) - (1 - _lower(n - losses, n))
    upper = (1 - _lower(n - wins, n)) - _lower(losses, n)
    return wins, losses, (wins - losses) / n, lower, upper


def cards(panel):
    for mode in MODES:
        rows = [p[mode] for p in panel.values()]
        n = len(rows)
        first = sum(r["first_pass"] for r in rows)
        eventual = sum(r["eventual_pass"] for r in rows)
        times = sorted(r["generation_seconds"] for r in rows)
        lo, hi = interval(eventual, n)
        yield (
            f"<article><h2>{mode.title()}</h2><strong>{eventual}/{n}</strong> final passes"
            f"<p>{first} passed on first proposal<br>95% Wilson interval {lo:.1%}–{hi:.1%}</p>"
            f"<p>Generation time<br>Median {median(times):.1f} s · "
            f"p95 {times[math.ceil(0.95 * n) - 1]:.1f} s</p></article>"
        )


def comparisons(panel):
    for a, b in combinations(reversed(MODES), 2):
        for label, key in (("First", "first_pass"), ("Final", "eventual_pass")):
            wins, losses, delta, low, high = paired(panel, a, b, key)
            yield (
                f"<tr><th scope='row'>{a.title()} − {b.title()}</th><td>{label}</td>"
                f"<td>{wins}</td><td>{losses}</td><td>{100 * delta:+.1f}</td>"
                f"<td>{100 * low:+.1f} to {100 * high:+.1f}</td></tr>"
            )


def detail(r):
    result = "first" if r["first_pass"] else "recovered" if r["eventual_pass"] else "failed"
    task, mode = r["task"], r["mode"]
    values = [
        mode.title(),
        r["attempts"],
        *(
            "Pass" if r[k] else "Fail"
            for k in ("visible", "extended", "independent", "eventual_pass")
        ),
        f"{r['generation_seconds']:.2f}",
        f"{r['validation_seconds']:.2f}",
        *(r[k] if r[k] is not None else "—" for k in ("peak_kib", "tokens")),
    ]
    cells = "".join(f"<td>{value}</td>" for value in values)
    return (
        f'<tr data-task="{task}" data-mode="{mode}" data-result="{result}">'
        f'<th scope="row"><a href="https://github.com/joakimarvidsson/pipelinebench/'
        f'blob/v0.4.0/incidents/{task}/problem.md">{task.replace("_", " ")}</a></th>'
        f"{cells}</tr>"
    )


def build_incidents(source, out):
    panel = validate(json.loads(source.read_text()))
    rows = [pair[mode] for pair in panel.values() for mode in MODES]
    retried = sum(r["attempts"] > 1 for r in rows)
    recovered = sum(r["eventual_pass"] and not r["first_pass"] for r in rows)
    retry = (
        f"Incidents with a retry · {retried}. Recoveries · {recovered}."
        if retried
        else "No incident triggered a retry. This run cannot measure recovery benefit."
    )
    misses = sum(r["visible"] and not r["first_pass"] for r in rows)
    page = (HERE / "incidents.html").read_text()
    inserts = {
        "CARDS": "".join(cards(panel)),
        "PAIRS": "".join(comparisons(panel)),
        "DETAIL": "".join(map(detail, rows)),
        "RETRY": retry,
        "MISSES": str(misses),
        "OPTIONS": "".join(f'<option value="{t}">{t.replace("_", " ")}</option>' for t in panel),
    }
    for tag, html in inserts.items():
        page = page.replace("{{" + tag + "}}", html)
    out.mkdir(exist_ok=True, parents=True)
    (out / "index.html").write_text(page)
    (out / "results.json").write_text(json.dumps(rows, indent=2, allow_nan=False) + "\n")
    with (out / "results.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
