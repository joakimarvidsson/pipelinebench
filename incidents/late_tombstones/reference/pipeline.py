import json
import sys

import policy


def run(data):
    state = {r[0]: r for r in data["initial"]}
    snapshots = []
    for batch in data["batches"]:
        for row in batch:
            k = row[0]
            if policy.wins(state.get(k), row):
                state[k] = row
        snapshots.append([[k, r[2]] for k, r in sorted(state.items()) if r[2] is not None])
    return [snapshots, [state[k] for k in sorted(state)]]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
