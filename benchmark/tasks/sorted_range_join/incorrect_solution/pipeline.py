import json
from pathlib import Path


def transform(data):
    if not data["windows"]:
        return []
    events = iter(list(data["events"]))
    row = next(events, None)
    out = []
    for a, b in data["windows"]:
        total = 0
        while row is not None and row[0] < b:
            if row[0] >= a:
                total += row[1]
            row = next(events, None)
        out.append(total)
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
