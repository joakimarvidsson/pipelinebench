import json
from pathlib import Path


def transform(data):
    present = {k for k, n in data["received"] if n > 0}
    return [k for k in dict.fromkeys(data["expected"]) if k not in present]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
