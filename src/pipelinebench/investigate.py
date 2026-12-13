"""Development-only night close track. No scored study data is loaded."""

import json
import random
from pathlib import Path

from pipelinebench.incidents import digest, matches, read_source, run_program

ROOT = Path(__file__).resolve().parents[2] / "investigations/close"
LIMIT_KIB = 32 * 1024


def cases(seed: int):
    rng = random.Random(seed)
    n = rng.randint(10, 1000)
    cash = rng.randint(100, 5000)
    snapshot = {"balances": {"A": cash}, "offset": n}

    def row(events=(), directory=None, unit="percent", count=100):
        return dict(
            snapshot=snapshot,
            events=list(events),
            directory=directory or {},
            signal=dict(unit=unit, buckets=[[4, count]]),
        )

    def ready(offset=n, exposure=4, **balances):
        return dict(
            state="ready", offset=offset, exposure=exposure, balances=balances or {"A": cash}
        )

    payment = [n + 1, "A", "1.00"]
    reversal = [n + 2, "A", "-0.25"]
    hold = {"state": "hold"}
    return [
        (
            "preview",
            json.loads((ROOT / "sample.json").read_text()),
            json.loads((ROOT / "preview.json").read_text()),
        ),
        ("resume", row([[n, "A", "1.00"], reversal, payment, payment]), ready(n + 2, A=cash + 75)),
        ("gap", row([reversal]), hold),
        ("conflict", row([payment, [n + 1, "B", "1.00"]]), hold),
        ("precision", row([[n + 1, "A", "0.29"]]), ready(n + 1, A=cash + 29)),
        (
            "ownership",
            row([[n + 1, "B", "1.00"]], {"A": "g", "B": "g"}),
            ready(n + 1, g=cash + 100),
        ),
        ("units", row(unit="bps", count=10000), ready()),
        ("memory", row(count=5000000), ready(exposure=200000)),
    ]


def grade(source, seed):
    panel = cases(seed)
    outputs = run_program(source, [r[1] for r in panel], timeout=360)
    outcomes = {}
    for (label, _, expected), response in zip(panel, outputs, strict=True):
        ok = matches(response, expected)
        outcomes[label] = dict(
            correct=ok,
            peak_kib=response[1] if response else None,
            passed=bool(ok and 0 < response[1] <= LIMIT_KIB),
        )
    return dict(
        source_hash=digest(source),
        cases_hash=digest(panel),
        checks=outcomes,
        passed=all(r["passed"] for r in outcomes.values()),
    )


def investigate(submission: Path, seed: int = 41):
    """Evaluate only a submitted four-module directory in disposable containers."""
    print(json.dumps(grade(read_source(ROOT, submission), seed), indent=2))
