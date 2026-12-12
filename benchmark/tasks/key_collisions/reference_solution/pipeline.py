import json
from pathlib import Path


def transform(data):
    from collections import defaultdict

    links = defaultdict(set)
    for key, account in data:
        key = key.strip().casefold()
        if key:
            links[key].add(account)
    return sorted(k for k, v in links.items() if len(v) > 1)


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
