import json
from pathlib import Path


def transform(data):
    import csv

    return [row for row in csv.reader(data) if len(row) == 2 and all(row)]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
