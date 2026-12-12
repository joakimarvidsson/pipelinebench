import json
from pathlib import Path


def transform(data):
    return [{k: [v, o, x] for k, v, o, x in sorted(batch)} for batch in data["batches"]]


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
