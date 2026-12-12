import json
from pathlib import Path


def transform(data):
    state = data["committed"].copy()
    pending = {k: set() for k in state}
    out = []
    for batch in data["batches"]:
        pending = {k: set() for k in state}
        for k, n, ok in batch:
            if ok and n > state[k]:
                pending[k].add(n)
            while state[k] + 1 in pending[k]:
                state[k] += 1
                pending[k].remove(state[k])
        out.append(state.copy())
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
