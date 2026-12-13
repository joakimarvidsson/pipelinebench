import json
import sys

import policy


def run(data):
    chosen = []
    for key in sorted(data["expected"]):
        matches = [r for r in data["deliveries"] if r[0] == key]
        if not matches:
            return None
        row = policy.choose(matches)
        if row is None:
            return None
        chosen.append(row)
    return [sum(r[3] for r in chosen), chosen]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
