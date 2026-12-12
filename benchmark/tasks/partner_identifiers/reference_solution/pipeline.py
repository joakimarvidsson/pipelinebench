import json
from pathlib import Path


def transform(data):
    out = []
    for value in data:
        key = value.strip()
        out.append(key if len(key) == 5 and key.isascii() and key.isdigit() else None)
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
