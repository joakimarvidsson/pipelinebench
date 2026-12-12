import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [["a", 0, 0], ["b", 1, 4]]
    assert json.loads(Path("output/result.json").read_text()) == expected
