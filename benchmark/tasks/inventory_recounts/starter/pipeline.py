import json
from pathlib import Path


def transform(data):
    balances = {name: quantity for name, (_, quantity) in data["counts"].items()}
    snapshots = []
    for batch in data["batches"]:
        for _, _, time, source, destination, units in batch:
            if time > data["counts"][source][0]:
                balances[source] -= units
                balances[destination] += units
        snapshots.append(balances.copy())
    return snapshots


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
