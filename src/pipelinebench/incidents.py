"""Score multi-file programs by value on the host. Never mount test code or answers."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import time
import uuid
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

import typer

from pipelinebench.isolation import IMAGE, LIMITS
from pipelinebench.tasks import task_path

ROOT = Path(__file__).resolve().parents[2] / "incidents"
MAX_PATCH = 128000

# Only inputs cross stdin. Launch a new interpreter for each input, bound writes and
# suppress candidate diagnostics. The host checks result count, types and values.
WORKER = """
import json, resource, subprocess, sys, tempfile
resource.setrlimit(resource.RLIMIT_FSIZE,(262144,262144))
for value in json.load(sys.stdin):
    with tempfile.TemporaryFile() as out:
        try:
            p=subprocess.run([sys.executable,'-B','pipeline.py'],
                input=json.dumps(value).encode(),stdout=out,stderr=subprocess.DEVNULL,timeout=8)
            out.seek(0)
            raw=out.read(262144)
            if p.returncode or len(raw)>=262144:
                raise ValueError()
            print(json.dumps([raw.decode(),resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss]))
        except (UnicodeError,ValueError,subprocess.TimeoutExpired):
            print("null")
"""


def canonical(data: Any) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(data: Any) -> str:
    return hashlib.sha256(canonical(data).encode()).hexdigest()


def read_source(task: Path, folder: Path) -> dict[str, str]:
    files = json.loads((task / "manifest.json").read_text())["editable"]
    if (
        not files
        or len(files) != len(set(files))
        or "pipeline.py" not in files
        or any(not re.fullmatch(r"[a-z][a-z0-9_]*\.py", n) for n in files)
    ):
        raise ValueError("Invalid file manifest")
    entries = {f.name for f in folder.iterdir() if f.name != "__pycache__"}
    if folder.is_symlink() or entries != set(files):
        raise ValueError("Only declared files permitted")
    code = {}
    total = 0
    for name in files:
        f = folder / name
        total += f.stat().st_size
        if f.is_symlink() or not f.is_file() or f.stat().st_nlink != 1 or total > MAX_PATCH:
            raise ValueError("Invalid source file or size")
        code[name] = f.read_text()
    return code


def run_program(source: dict[str, str], inputs: list, timeout: int = 90) -> list:
    """A fresh offline container for every case. No state crosses case boundaries."""
    deadline = time.monotonic() + timeout
    outputs = []
    for value in inputs:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise subprocess.TimeoutExpired("incident", timeout)
        outputs.extend(_container(source, [value], remaining))
    return outputs


def _container(source: dict[str, str], inputs: list, timeout: float) -> list:
    name = "incident-" + uuid.uuid4().hex
    with TemporaryDirectory() as td:
        root = Path(td)
        root.chmod(0o755)
        (root / "output").mkdir()
        for filename, content in source.items():
            if not re.fullmatch(r"[a-z][a-z0-9_]*\.py", filename):
                raise ValueError("Invalid path")
            (root / filename).write_text(content)
            (root / filename).chmod(0o644)
        args = [
            "docker",
            "run",
            "-i",
            "--rm",
            "--name",
            name,
            *LIMITS,
            "--mount",
            f"type=bind,src={root},dst=/task,readonly",
            IMAGE,
            "python",
            "-I",
            "-c",
            WORKER,
        ]
        try:
            proc = subprocess.run(
                args,
                input=canonical(inputs),
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            subprocess.run(
                ["docker", "rm", "-f", name], capture_output=True, timeout=15, check=False
            )
            raise
        if proc.returncode:
            raise RuntimeError(f"Evaluator interrupted ({proc.returncode}). No credit recorded.")
        lines = proc.stdout.splitlines()
        if len(lines) != len(inputs):
            raise RuntimeError("Incomplete evaluator response")
        return [json.loads(line) for line in lines]


def matches(response: Any, expected: Any) -> bool:
    if not response:
        return False

    def unique(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("Duplicate key")
        return dict(pairs)

    try:
        value = json.loads(response[0], object_pairs_hook=unique)
        return canonical(value) == canonical(expected)
    except (ValueError, TypeError, IndexError, RecursionError):
        return False


def score(
    task: Path, submission: Path, pack: Path | None = None, visible_only: bool = False
) -> dict[str, Any]:
    source = read_source(task, submission)
    stages = {"visible": task / "public.json", "extended": task / "evaluation.json"}
    if visible_only:
        stages.pop("extended")
    elif pack:
        stages["independent"] = pack / (task.name + ".json")
    cases = {k: json.loads(v.read_text()) for k, v in stages.items()}
    if not all(isinstance(values, list) and values for values in cases.values()):
        raise ValueError("Empty case set")
    flat = [c for values in cases.values() for c in values]
    start = time.monotonic()
    outputs = run_program(source, [c["input"] for c in flat])
    result = iter(outputs)
    checks = {}
    for stage, group in cases.items():
        flags = [matches(next(result), item["expected"]) for item in group]
        checks[stage] = sum(flags) == len(group)
    return dict(
        task=task.name,
        version=json.loads((task / "manifest.json").read_text())["version"],
        source_hash=digest(source),
        cases_hash=digest(cases),
        seconds=round(time.monotonic() - start, 3),
        peak_kib=max((r[1] for r in outputs if r), default=None),
        checks=checks,
        passed=all(checks.values()),
    )


def incident(task_id: str, submission: Path, pack: Path | None = None):
    """Score a directory containing exactly the editable incident files."""
    task = task_path(task_id, ROOT)
    typer.echo(canonical(score(task, submission, pack)))


def control(task: Path, pack: Path | None = None):
    rows = {}
    for name in ("starter", "reference", "partial1", "partial2"):
        record = score(task, task / name, pack)
        checks = record["checks"]
        if name == "reference":
            ok = record["passed"]
        elif name == "starter":
            ok = not checks["visible"]
        else:
            ok = (
                checks["visible"]
                and not checks["extended"]
                and not checks.get("independent", False)
            )
        if not ok:
            raise ValueError(f"Unexpected control: {task.name}/{name}: {checks}")
        rows[name] = record
    return rows


def incident_controls(pack: Path | None = None):
    """Run all four controls per incident and print a sanitized record."""
    tasks = sorted(p.parent for p in ROOT.glob("*/manifest.json"))
    if len(tasks) != 12:
        raise ValueError("Expected 12 incidents")
    for task in tasks:
        typer.echo(canonical(control(task, pack)))
