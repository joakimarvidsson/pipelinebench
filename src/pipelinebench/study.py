"""Batch evaluation and paired reporting for a fixed task sample."""

import json
import subprocess
from math import ceil, sqrt
from pathlib import Path
from statistics import median

import typer

from pipelinebench import __version__
from pipelinebench.isolation import IMAGE, isolated, pack_digest
from pipelinebench.schema import Attempt, utc_now_iso
from pipelinebench.tasks import discover_tasks


def doctor():
    """Require a local container runtime and prebuilt image."""
    for cmd in (["docker", "info"], ["docker", "image", "inspect", IMAGE]):
        if subprocess.run(cmd, capture_output=True, timeout=15).returncode:
            raise typer.BadParameter("Start Docker and run docker build -t pipelinebench:0.3 .")
    typer.echo("Docker and evaluator image available")


def validate_tasks():
    """Validate required task files and metadata."""
    tasks = discover_tasks()
    for t in tasks:
        for item in [
            "problem.md",
            "starter/pipeline.py",
            "reference_solution/pipeline.py",
            "incorrect_solution/pipeline.py",
            "tests",
            "evaluation",
        ]:
            if not (t.task_dir / item).exists():
                raise typer.BadParameter(f"{t.id}: missing {item}")
    if len(set(t.id for t in tasks)) < 37:
        raise typer.BadParameter("Expected at least 37 unique tasks")
    typer.echo(f"{len(tasks)} task manifests complete")


def evaluate_suite(submissions: Path, output: Path, agent: str, pack: Path | None = None):
    """Score one attempt per supplied task. Preserve separate files for retries."""
    doctor()
    tasks = [t for t in discover_tasks() if (submissions / t.id).is_dir()]
    if not tasks or output.exists():
        raise typer.BadParameter("Supply task directories and a new output file")
    digest = pack_digest(pack) if pack else None
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    rows = []
    for t in tasks:
        root = submissions / t.id
        meta = root / "attempt.json"
        attempt = Attempt.model_validate_json(meta.read_bytes()) if meta.exists() else Attempt()
        public = isolated(t, root, visible=True)
        final = isolated(t, root, pack=pack)
        rows.append(
            dict(
                task=t.id,
                category=t.category,
                difficulty=t.difficulty,
                agent=agent,
                version=__version__,
                task_version=t.version,
                commit=commit,
                mode="private" if pack else "public",
                pack_digest=digest,
                pack_version="1" if digest else None,
                at=utc_now_iso(),
                visible=public.passed,
                passed=final.passed and public.passed,
                seconds=round(public.duration_seconds + final.duration_seconds, 3),
                failure=public.error_summary or final.error_summary,
                **attempt.model_dump(),
            )
        )
        output.write_text(json.dumps(rows, indent=2) + "\n")


def interval(k: int, n: int):
    z = 1.96
    p = k / n
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    spread = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(center - spread, 5), round(center + spread, 5)]


def report(results: Path):
    """Summarize a single run with Wilson intervals and evaluation latency."""
    rows = json.loads(results.read_text())
    times = sorted(r["seconds"] for r in rows)
    n = len(rows)
    k = sum(r["passed"] for r in rows)
    typer.echo(
        json.dumps(
            dict(
                n=n,
                passed=k,
                wilson95=interval(k, n),
                median=median(times),
                p95=times[ceil(0.95 * n) - 1],
            )
        )
    )


def compare(left: Path, right: Path):
    """Report matched wins and losses. Reject unequal task panels."""

    def panel(path):
        rows = json.loads(path.read_text())
        data = {
            (
                r["task"],
                r["task_version"],
                r["commit"],
                r["mode"],
                r["pack_digest"],
                r.get("prompt"),
                tuple(sorted(r.get("tools") or [])),
                r.get("retries"),
                r.get("budget_seconds"),
            ): r["passed"]
            for r in rows
        }
        if not data or len({r["task"] for r in rows}) != len(rows):
            raise typer.BadParameter("Expected one attempt per task")
        return data

    a, b = panel(left), panel(right)
    if a.keys() != b.keys():
        raise typer.BadParameter("Unmatched evaluation conditions")
    typer.echo(
        json.dumps(
            dict(
                n=len(a),
                left_only=sum(a[k] and not b[k] for k in a),
                right_only=sum(b[k] and not a[k] for k in a),
            )
        )
    )
