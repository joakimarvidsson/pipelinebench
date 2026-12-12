import json
from pathlib import Path


def transform(data):
    import re
    from decimal import Decimal

    accepted, rejected = [], []
    for row in data:
        amounts = []
        if "amount" in row:
            text = row["amount"]
            if not isinstance(text, str) or not re.fullmatch(r"-?[0-9]+(?:[.][0-9]{1,2})?", text):
                rejected.append(row["id"])
                continue
            amounts.append(int(Decimal(text) * 100))
        if "amount_cents" in row:
            amounts.append(row["amount_cents"])
        if not amounts or any(type(x) is not int or x != amounts[0] for x in amounts):
            rejected.append(row["id"])
        else:
            accepted.append([row["id"], amounts[0]])
    return {"accepted": accepted, "rejected": rejected}


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
