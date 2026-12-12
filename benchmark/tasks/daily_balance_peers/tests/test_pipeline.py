import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [["x", 1, 5], ["x", 2, 11]]
    assert json.loads(Path("output/result.json").read_text()) == expected
