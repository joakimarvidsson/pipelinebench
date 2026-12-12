import json
from pathlib import Path


def transform(data):
    used = 0
    for status in data["log"][: data["max_attempts"]]:
        used += 1
        if status in ("ok", "fatal"):
            return [used, status]
    return [used, "exhausted" if used == data["max_attempts"] else "pending"]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
