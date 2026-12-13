import json
import sys

import policy


def run(data):
    log = data["log"]
    records = {}
    conflicts = set()
    for gen, prefix in data["checkpoints"]:
        if gen in records and records[gen] != prefix:
            conflicts.add(gen)
        records[gen] = prefix
    for gen in sorted(records, reverse=True):
        prefix = records[gen]
        if gen not in conflicts and policy.valid(log, prefix):
            return [gen, log[len(prefix) :]]
    return [0, log]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
