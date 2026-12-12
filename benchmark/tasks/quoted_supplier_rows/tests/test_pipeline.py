import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [["a", "milk, oat"]]
    assert json.loads(Path("output/result.json").read_text()) == expected
