import json
from pathlib import Path


def transform(data):
    return [next((v for k, v in data["prices"] if k == key), None) for key in data["queries"]]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
