import json
from pathlib import Path


def transform(data):
    return [
        [
            key
            for key, feature, end, published in data["rows"]
            if t - data["w"] <= feature and end < t - data["embargo"] and published <= t
        ]
        for t in data["starts"]
    ]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
