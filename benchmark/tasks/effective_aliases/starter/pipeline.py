import json
from pathlib import Path


def transform(data):
    out = []
    for key, t in data["queries"]:
        hits = {
            v for k, a, b, v in data["mappings"] if k == key and a <= t and (b is None or t <= b)
        }
        out.append(next(iter(hits), None) if len(hits) <= 1 else "AMBIGUOUS")
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
