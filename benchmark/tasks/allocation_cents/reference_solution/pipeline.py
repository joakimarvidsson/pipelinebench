import json
from pathlib import Path


def transform(data):
    total = sum(w for _, w in data["items"])
    n = abs(data["cents"])
    parts = {k: divmod(n * w, total) for k, w in data["items"]}
    left = n - sum(q for q, _ in parts.values())
    extra = set(sorted(parts, key=lambda k: (-parts[k][1], k))[:left])
    sign = -1 if data["cents"] < 0 else 1
    return [[k, sign * (q + int(k in extra))] for k, (q, _) in parts.items()]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
