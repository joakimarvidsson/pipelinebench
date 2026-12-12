import json
from pathlib import Path


def transform(data):
    a, b = data["start"], data["stop"]
    if a >= b:
        return 0
    total = 0
    for page in data["pages"]:
        if page["lo"] is not None and (page["hi"] < a or page["lo"] >= b):
            continue
        total += sum(x for x in page["values"] if a <= x <= b)
    return total


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
