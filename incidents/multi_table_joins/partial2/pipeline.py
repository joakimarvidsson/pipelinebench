import json
import sys

import policy


def run(data):
    charges = policy.amounts(data["items"])
    credits = policy.amounts(data["credits"])
    buckets = {}
    for order, customer in data["orders"]:
        n, net = buckets.get(customer, (0, 0))
        buckets[customer] = (n + 1, net + max(0, charges.get(order, 0) - credits.get(order, 0)))
    return [[customer, n, net] for customer, (n, net) in sorted(buckets.items())]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
