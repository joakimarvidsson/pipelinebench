import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [[1, 5, "a"], [5, None, "b"]]
    assert json.loads(Path("output/result.json").read_text()) == expected
