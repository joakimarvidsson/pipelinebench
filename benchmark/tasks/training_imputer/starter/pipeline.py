import json
from pathlib import Path


def transform(data):
    from statistics import median

    fills = []
    for column in zip(*data["train"], *data["validation"], strict=True):
        known = [x for x in column if x is not None]
        fills.append(median(known) if known else 0)
    return [
        [x if x is not None else fills[i] for i, x in enumerate(row)] for row in data["validation"]
    ]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
