import json
from pathlib import Path


def transform(data):
    from datetime import datetime, timedelta

    return [
        (datetime.fromisoformat(x) - timedelta(hours=4, seconds=1)).date().isoformat() for x in data
    ]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
