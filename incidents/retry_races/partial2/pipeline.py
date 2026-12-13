import json
import sys

import policy


def run(data):
    leases = {}
    result = {}
    for tick, job, token, action, value in sorted(
        data["events"], key=lambda r: (r[0], r[3] != "lease")
    ):
        if job in result:
            continue
        current = leases.get(job)
        if action == "lease":
            if not current or token >= current[0]:
                leases[job] = (token, tick + value)
        elif policy.active(current, token, tick):
            result[job] = [job, token, value]
    return [result[j] for j in sorted(result)]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
