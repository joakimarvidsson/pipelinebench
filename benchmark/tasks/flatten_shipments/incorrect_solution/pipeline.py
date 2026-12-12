import json
from pathlib import Path


def transform(data):
    rows = []
    for ship in data:
        items = ship.get("items") or []
        if not items:
            rows.append([ship["id"], None, None, 0])
        for i, item in enumerate(items):
            rows.append([ship["id"], i, item["sku"], item.get("qty") or 1])
    return rows


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
