import json
import sys

import policy


def run(data):
    totals = {}
    for utc, cents in data["events"]:
        day = policy.day(utc, {**data, "cutoff": 0})
        n, amount = totals.get(day, (0, 0))
        totals[day] = (n + 1, amount + cents)
    return [[d, n, x] for d, (n, x) in sorted(totals.items()) if x]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
