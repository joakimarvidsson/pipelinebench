import json
import os
from pathlib import Path

import pytest
from typer.testing import CliRunner

from pipelinebench.cli import app
from pipelinebench.isolation import execute, isolated
from pipelinebench.study import interval
from pipelinebench.tasks import load_task


def test_wilson():
    assert interval(0, 10) == [0, 0.27754]
    assert interval(5, 10) == [0.23659, 0.76341]


def test_compare(tmp_path):
    row = dict(
        task="a", task_version="1", commit="abc", mode="private", pack_digest="1", passed=True
    )
    a, b = [tmp_path / name for name in ("a", "b")]
    a.write_text(json.dumps([row]))
    b.write_text(json.dumps([{**row, "passed": False}]))
    result = CliRunner().invoke(app, ["compare", str(a), str(b)])
    assert json.loads(result.stdout)["left_only"] == 1
    b.write_text(json.dumps([{**row, "pack_digest": "2"}]))
    assert CliRunner().invoke(app, ["compare", str(a), str(b)]).exit_code == 2


def test_no_link(tmp_path):
    (tmp_path / "starter").mkdir()
    (tmp_path / "starter/pipeline.py").symlink_to(Path(__file__).resolve())
    with pytest.raises(ValueError):
        isolated(load_task("late_arriving_cdc"), tmp_path)


@pytest.mark.skipif(os.getenv("PB_DOCKER") != "1", reason="opt-in container integration")
def test_limits(tmp_path):
    (tmp_path / "output").mkdir()
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests/test_limits.py").write_text("""
from pathlib import Path
import os
import pytest

def test_constraints():
    assert os.getuid()==65534
    assert Path('/proc/net/route').read_text().strip().count(chr(10)) == 0
    for p in Path('/sys/class/net').iterdir():
        assert not p.is_dir() or p.name=='lo' or (p/'operstate').read_text().strip()=='down'
    assert not Path('/var/run/docker.sock').exists()
    with pytest.raises(OSError):
        Path('/task/change').touch()
    Path('/task/output/ok').touch()
    cg=Path('/sys/fs/cgroup')
    assert int((cg/'memory.max').read_text())==1073741824
    assert int((cg/'pids.max').read_text())==64
    quota,period=map(int,(cg/'cpu.max').read_text().split())
    assert quota==period
""")
    assert execute(tmp_path) == 0
    assert not (tmp_path / "output/ok").exists()


def test_preserves_existing_paths(tmp_path):
    from pipelinebench.workspace import prepare_workspace

    task = load_task("late_arriving_cdc")
    project = tmp_path / "project"
    project.mkdir()
    original = project / "important.txt"
    original.write_text("preserve")
    link = tmp_path / "redirect"
    link.symlink_to(project, target_is_directory=True)
    for path in (project, link):
        with pytest.raises(FileExistsError):
            prepare_workspace(task, path)
        assert original.read_text() == "preserve"


def test_task_names_are_local(tmp_path):
    from pipelinebench.tasks import TaskLoadError, task_path

    (tmp_path / "alias").symlink_to(tmp_path, target_is_directory=True)
    for name in ("../other", "alias", "nested/task", "/tmp"):
        with pytest.raises(TaskLoadError):
            task_path(name, tmp_path)
