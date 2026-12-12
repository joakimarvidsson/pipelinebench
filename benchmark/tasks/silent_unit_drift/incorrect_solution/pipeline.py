import json
from pathlib import Path


def transform(data):
    accepted, rejected = [], []
    for row in data:
        try:
            cents = (
                row["amount_cents"] if "amount_cents" in row else round(float(row["amount"]) * 100)
            )
            accepted.append([row["id"], cents])
        except (KeyError, TypeError, ValueError):
            rejected.append(row["id"])
    return {"accepted": accepted, "rejected": rejected}


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
