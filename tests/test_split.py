import json
import shutil

import pytest
from typer.testing import CliRunner

from pipelinebench.cli import app
from pipelinebench.runner import evaluate_submission, run_validation
from pipelinebench.tasks import load_task
from pipelinebench.workspace import prepare_workspace


@pytest.mark.parametrize(
    "name",
    ["inventory_recounts", "late_arriving_cdc", "point_in_time_features", "silent_unit_drift"],
)
def test_split(name, tmp_path):
    task = load_task(name)
    workspace = prepare_workspace(task, tmp_path / name)
    for excluded in ["reference_solution", "incorrect_solution", "evaluation"]:
        assert not (workspace / excluded).exists()
    assert run_validation(task, workspace).return_code == 1
    target = workspace / "starter/pipeline.py"
    shutil.copy2(task.task_dir / "incorrect_solution/pipeline.py", target)
    assert run_validation(task, workspace).passed
    result = evaluate_submission(task, workspace)
    assert result.return_code == 1
    assert "AssertionError" in result.stdout_tail or "E       assert" in result.stdout_tail
    shutil.copy2(task.task_dir / "reference_solution/pipeline.py", target)
    (workspace / "tests/test_pipeline.py").write_text("raise RuntimeError()")
    result = evaluate_submission(task, workspace)
    assert result.passed, result.stdout_tail
    assert result.test_count == 3
    assert (workspace / "tests/test_pipeline.py").read_text() == "raise RuntimeError()"


def test_attempt_metadata(tmp_path):
    name = "late_arriving_cdc"
    workspace = prepare_workspace(load_task(name), tmp_path / name)
    metadata = tmp_path / "metadata.json"
    args = ["evaluate", "--trusted-local", name, "-s", str(workspace), "--metadata", str(metadata)]
    metadata.write_text('{"retries":-1}')
    assert CliRunner().invoke(app, args).exit_code == 2
    metadata.write_text('{"retries":0,"cost_usd":0,"model":"example","agent_version":"test"}')
    assert CliRunner().invoke(app, args).exit_code == 0
    result = json.loads((workspace / ".pipelinebench-result.json").read_text())[0]
    assert result["attempt"]["retries"] == 0
    assert result["attempt"]["cost_usd"] == 0
    assert result["workspace_path"] == str(workspace.resolve())
