import json
from pathlib import Path


def transform(data):
    return [
        [s["id"], i, p["sku"], p.get("qty", 1)]
        for s in data
        for i, p in enumerate(s.get("items", []))
    ]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
