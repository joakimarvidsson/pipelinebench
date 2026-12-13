import json
import sys

import policy


def run(data):
    loads = [[0, []] for _ in range(data["workers"])]
    for key, size in policy.ranked(data["partitions"]):
        choice = min(range(len(loads)), key=lambda i: (loads[i][0], len(loads[i][1]), i))
        loads[choice][0] += size
        loads[choice][1].append(key)
    return loads


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
