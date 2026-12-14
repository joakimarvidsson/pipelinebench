"""Build only reviewed aggregate data. No agent code or logs are executed."""

import csv
import json
import math
import re
from pathlib import Path
from statistics import median

from pipelinebench.study import interval

HERE = Path(__file__).parent
OUT = HERE / "_site"


def validate(rows):
    pairs = {}
    for r in rows:
        if r["agent"] not in ("Claude", "Codex") or r["retries"] != 0:
            raise ValueError("Expected first attempts from the matched pilot")
        for field in ("task", "category", "difficulty"):
            if not re.fullmatch("[a-z0-9_]+", r[field]):
                raise ValueError(field)
        if type(r["passed"]) is not bool or type(r["visible"]) is not bool:
            raise ValueError("Boolean outcome required")
        if r["passed"] and not r["visible"]:
            raise ValueError("Inconsistent outcome")
        if not 0 < r["elapsed_seconds"] <= 600:
            raise ValueError("Invalid generation time")
        key = tuple(
            r[k]
            for k in (
                "task",
                "category",
                "difficulty",
                "prompt",
                "commit",
                "mode",
                "pack_digest",
                "version",
                "task_version",
            )
        )
        pair = pairs.setdefault(key, {})
        if r["agent"] in pair:
            raise ValueError("Duplicate attempt")
        pair[r["agent"]] = r["passed"]
    if (
        len(pairs) != 12
        or len({k[0] for k in pairs}) != 12
        or any(len(v) != 2 for v in pairs.values())
    ):
        raise ValueError("Expected twelve complete pairs")
    return pairs


def build():
    raw = (HERE / "pilot.json").read_text()
    rows = json.loads(raw)
    pairs = validate(rows)
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(raw)
    with (OUT / "results.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    lines = [
        "# PipelineBench 0.3.0 · independent pilot",
        "",
        "| Tool | Example | Full | 95% Wilson | Median (s) | p95 (s) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for agent in ("Claude", "Codex"):
        data = [r for r in rows if r["agent"] == agent]
        times = sorted(r["elapsed_seconds"] for r in data)
        n = len(times)
        k = sum(r["passed"] for r in data)
        lo, hi = interval(k, n)
        lines.append(
            f"| {agent} | {sum(r['visible'] for r in data)}/{n} | {k}/{n} | "
            f"{lo:.1%}–{hi:.1%} | {median(times):.1f} | {times[math.ceil(0.95 * n) - 1]:.1f} |"
        )
    lines += [
        "",
        "One attempt per task. Times measure generation. No retry study in this pilot.",
        "",
    ]
    for a, b in (("Codex", "Claude"), ("Claude", "Codex")):
        lines.append(f"- {a} alone passed {sum(v[a] and not v[b] for v in pairs.values())} tasks.")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    template = (HERE / "template.html").read_text()
    source = HERE / "incident-pilot.json"
    if source.exists():
        if __package__:
            from .incidents import build_incidents
        else:
            from incidents import build_incidents

        build_incidents(source, OUT / "incidents")
        template = template.replace("</header>", '<a href="incidents/">Incident study</a></header>')
    source = HERE / "cross-provider.csv"
    if source.exists():
        if __package__:
            from .cross_provider import build_cross_provider
        else:
            from cross_provider import build_cross_provider

        build_cross_provider(source, OUT / "cross-provider")
        template = template.replace(
            "</header>", '<a href="cross-provider/">Cross-provider study</a></header>'
        )
    (OUT / "index.html").write_text(template.replace("DATA_HERE", raw.replace("<", "\\u003c")))


if __name__ == "__main__":
    build()
