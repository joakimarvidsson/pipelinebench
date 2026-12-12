import json
from pathlib import Path


def transform(data):
    state = data["state"].copy()
    snapshots = []
    for batch in data["batches"]:
        for key, version, offset, value in batch:
            if key not in state or [version, offset] > state[key][:2]:
                state[key] = [version, offset, value]
        snapshots.append(state.copy())
    return snapshots


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
