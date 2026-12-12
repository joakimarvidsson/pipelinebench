import json
from pathlib import Path


def transform(data):
    from collections import defaultdict

    staged = defaultdict(set)
    current = data["current"]
    published = []
    for key, part in data["events"]:
        if part is not None:
            staged[key].add(part)
        else:
            parts = staged.pop(key, set())
            if set(data["required"]) <= parts:
                current = max(current, key)
            published.append(current)
    return published


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
