"""Run only submitted source in a fresh, bounded, offline evaluator."""

import hashlib
import shutil
import subprocess
import time
import uuid
from pathlib import Path
from tempfile import TemporaryDirectory

from pipelinebench.schema import TaskSpec, ValidationResult, utc_now_iso
from pipelinebench.workspace import prepare_workspace

IMAGE = "pipelinebench:0.3"
LIMITS = [
    "--network=none",
    "--read-only",
    "--cap-drop=ALL",
    "--security-opt=no-new-privileges",
    "--cpus=1",
    "--memory=1g",
    "--memory-swap=1g",
    "--pids-limit=64",
    "--user=65534:65534",
    "--tmpfs=/tmp:rw,mode=1777,nosuid,nodev,size=64m",
    "--tmpfs=/task/output:rw,mode=1777,nosuid,nodev,size=64m",
    "--log-driver=none",
    "--pull=never",
]


def pack_digest(pack: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(pack.glob("*/test_private.py")):
        digest.update(
            file.parent.name.encode() + b"\0" + hashlib.sha256(file.read_bytes()).digest()
        )
    return digest.hexdigest()


def execute(folder: Path, timeout: int = 120) -> int:
    name = "pb-" + uuid.uuid4().hex
    args = [
        "docker",
        "run",
        "--rm",
        "--name",
        name,
        *LIMITS,
        "--mount",
        f"type=bind,src={folder},dst=/task,readonly",
        IMAGE,
    ]
    try:
        status = subprocess.run(
            args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout, check=False
        ).returncode
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "rm", "-f", name], capture_output=True, timeout=15, check=False)
        return 124
    if status not in (0, 1, 137):
        raise RuntimeError("Container unavailable. Check docker info and build pipelinebench:0.3")
    return status


def isolated(task: TaskSpec, submission: Path, pack: Path | None = None, visible: bool = False):
    assert task.task_dir is not None
    root = submission.resolve(strict=True)
    source = root / "starter/pipeline.py"
    if (
        source.resolve(strict=True) != source
        or not source.is_file()
        or source.stat().st_size > 1_000_000
        or source.stat().st_nlink != 1
    ):
        raise ValueError("Expected a regular standalone starter/pipeline.py under 1 MB")
    with TemporaryDirectory() as tmp:
        folder = prepare_workspace(task, Path(tmp) / "workspace")
        (folder / "output").mkdir()
        (folder / "starter/pipeline.py").write_bytes(source.read_bytes())
        if not visible:
            shutil.copytree(task.task_dir / "evaluation", folder / "tests/evaluation")
            if pack:
                shutil.copyfile(
                    pack / task.id / "test_private.py", folder / "tests/test_private.py"
                )
        for file in folder.rglob("*"):
            file.chmod(0o755 if file.is_dir() else 0o644)
        start = utc_now_iso()
        tick = time.monotonic()
        code = execute(folder)
        return ValidationResult(
            task_id=task.id,
            title=task.title,
            category=task.category,
            difficulty=task.difficulty,
            passed=code == 0,
            duration_seconds=round(time.monotonic() - tick, 3),
            command="docker run " + IMAGE,
            return_code=code,
            stdout_tail="",
            stderr_tail="",
            started_at=start,
            finished_at=utc_now_iso(),
            workspace_path=str(root),
            error_summary={0: "", 124: "timeout", 137: "resource limit"}.get(
                code, "validation failed"
            ),
        )
