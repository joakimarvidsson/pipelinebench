import json
import subprocess
import sys
from pathlib import Path


def test_example():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    expected = [["m", 1, 6], ["m", 7, 9]]
    assert json.loads(Path("output/result.json").read_text()) == expected
