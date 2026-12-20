import json
import subprocess
import sys
from pathlib import Path


def test_retry_then_correction():
    subprocess.run([sys.executable, "starter/pipeline.py"], check=True)
    assert json.loads(Path("output/result.json").read_text()) == [
        {"West": 16, "East": 7},
        {"West": 15, "East": 8},
    ]
