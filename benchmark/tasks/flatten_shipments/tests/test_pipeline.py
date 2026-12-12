import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [[1, 0, "P", 1], [2, None, None, 0]]
    assert json.loads(Path("output/result.json").read_text()) == expected
