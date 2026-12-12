import json
from pathlib import Path


def transform(data):
    return [
        sum(v for k, e, a, v in data["observations"] if k == s and t - 24 <= e < t and a <= t)
        for s, t in data["queries"]
    ]


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
