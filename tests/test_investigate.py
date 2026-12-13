import json
import subprocess
import sys
from unittest.mock import patch

from pipelinebench.investigate import LIMIT_KIB, ROOT, cases, grade, read_source


def test_seed_and_references():
    assert cases(41) == cases(41)
    assert cases(41) != cases(42)
    for name in ("starter", "reference"):
        read_source(ROOT, ROOT / name)
        for label, value, expected in cases(41):
            run = subprocess.run(
                [sys.executable, "-B", "pipeline.py"],
                cwd=ROOT / name,
                input=json.dumps(value),
                text=True,
                capture_output=True,
                timeout=8,
                check=True,
            )
            assert (json.loads(run.stdout) == expected) == (
                name == "reference" or label in {"preview", "memory"}
            )


def test_grading_keeps_answers_out_and_rejects_excess_rss():
    rows = cases(92)
    responses = [[json.dumps(expected), LIMIT_KIB] for _, _, expected in rows]
    with patch("pipelinebench.investigate.run_program", return_value=responses) as runner:
        assert grade({}, 92)["passed"]
        assert runner.call_args.args[1] == [r[1] for r in rows]
        responses[-1][1] += 1
        result = grade({}, 92)
        assert not result["passed"]
        assert result["checks"]["memory"]["correct"]
        responses[-1] = None
        assert not grade({}, 92)["passed"]
