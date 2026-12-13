import json
import os
import subprocess
from unittest.mock import patch

import pytest

from pipelinebench.incidents import ROOT, matches, read_source, run_program, score


@pytest.mark.parametrize("raw", ["true", '{"n":1,"n":2}', "NaN", "Infinity", "1\n1", ""])
def test_rejects_ambiguous_or_wrong_output(raw):
    assert not matches([raw, 0], 1)


def test_manifest_and_patch_limits(tmp_path):
    task = ROOT / "checkpoint_corruption"
    (tmp_path / "pipeline.py").write_text("pass")
    with pytest.raises(ValueError):
        read_source(task, tmp_path)
    (tmp_path / "policy.py").symlink_to(tmp_path / "pipeline.py")
    with pytest.raises(ValueError):
        read_source(task, tmp_path)
    (tmp_path / "policy.py").unlink()
    (tmp_path / "policy.py").write_bytes(b"x" * 128001)
    with pytest.raises(ValueError):
        read_source(task, tmp_path)
    (tmp_path / "policy.py").write_text("pass")
    (tmp_path / "tests.py").write_text("pass")
    with pytest.raises(ValueError):
        read_source(task, tmp_path)


def test_answers_never_cross_runner_boundary():
    task = ROOT / "checkpoint_corruption"
    cases = [
        r for n in ("public", "evaluation") for r in json.loads((task / (n + ".json")).read_text())
    ]
    with patch("pipelinebench.incidents.run_program", return_value=[None] * len(cases)) as run:
        result = score(task, task / "reference")
    assert run.call_args.args[1] == [r["input"] for r in cases]
    assert not result["passed"]


def test_timeout_removes_only_owned_container():
    with (
        patch(
            "pipelinebench.incidents.subprocess.run",
            side_effect=[subprocess.TimeoutExpired("docker", 1), None],
        ) as run,
        pytest.raises(subprocess.TimeoutExpired),
    ):
        run_program({"pipeline.py": "pass"}, [{}], 1)
    args = run.call_args_list[0].args[0]
    assert run.call_args_list[1].args[0] == ["docker", "rm", "-f", args[args.index("--name") + 1]]


@pytest.mark.skipif(os.getenv("PB_DOCKER") != "1", reason="Docker integration")
def test_only_source_mounted():
    program = """import json,os
print(json.dumps(sorted(os.listdir('.'))))"""
    assert matches(run_program({"pipeline.py": program}, [{}])[0], ["output", "pipeline.py"])
    assert run_program({"pipeline.py": "print('x'*300000)"}, [{}]) == [None]


def test_visible_only_never_reads_holdouts(tmp_path):
    task = ROOT / "checkpoint_corruption"
    with patch("pipelinebench.incidents.run_program", return_value=[None] * 10):
        result = score(task, task / "starter", tmp_path, visible_only=True)
    assert result["checks"] == {"visible": False}


@pytest.mark.skipif(os.getenv("PB_DOCKER") != "1", reason="Docker integration")
def test_scratch_is_disposable():
    code = """from pathlib import Path
p=Path('/tmp/marker')
print(int(p.exists()))
p.touch()
"""
    assert [r[0].strip() for r in run_program({"pipeline.py": code}, [{}, {}])] == ["0", "0"]
