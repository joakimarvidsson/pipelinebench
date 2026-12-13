import json
import sys

import policy


def run(data):
    failed = []
    if not policy.reconcile(data["raw"], data["compact"]):
        failed.append("compact")
    totals = {}
    for key, value in data["compact"]:
        n, total = totals.get(key, (0, 0))
        totals[key] = (n + 1, total + value)
    expected = [[k, n, total] for k, (n, total) in totals.items()]
    if sorted(expected) != sorted(data["published"]):
        failed.append("published")
    return failed


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
