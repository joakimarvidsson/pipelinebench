import json
from pathlib import Path


def transform(data):
    counts = data["counts"]
    latest = {}
    snapshots = []
    for batch in data["batches"]:
        for transfer_id, revision, time, source, destination, units in batch:
            if transfer_id not in latest or revision > latest[transfer_id][0]:
                latest[transfer_id] = revision, time, source, destination, units

        balances = {name: quantity for name, (_, quantity) in counts.items()}
        for _, time, source, destination, units in latest.values():
            if time > counts[source][0]:
                balances[source] -= units
            if time > counts[destination][0]:
                balances[destination] += units
        snapshots.append(balances)
    return snapshots


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
