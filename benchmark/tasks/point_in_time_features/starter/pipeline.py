import json
from pathlib import Path


def transform(data):
    return [sum(row[3] for row in data["observations"]) for _ in data["queries"]]


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
