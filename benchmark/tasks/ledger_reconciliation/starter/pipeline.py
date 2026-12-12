import json
from pathlib import Path


def transform(data):
    from collections import Counter

    totals = Counter()
    for _, batch, _ccy, amount in set(map(tuple, data)):
        totals[batch, "ALL"] += amount
    return [[k, c, n] for (k, c), n in sorted(totals.items()) if n]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
