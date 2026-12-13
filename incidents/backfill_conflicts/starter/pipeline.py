import json
import sys

import policy


def run(data):
    history = data["archive"] + data["backfill"]
    bad = policy.conflicts(data["backfill"])
    best = {}
    for k, v, n in history:
        if k not in bad and (k not in best or str(v) > str(best[k][1])):
            best[k] = [k, v, n]
    return [sorted(bad), [best[k] for k in sorted(best)]]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
