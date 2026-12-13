import json
import sys

import policy


def run(data):
    result = []
    for day in data["queries"]:
        latest = {}
        for row in sorted(data["revisions"], key=lambda r: -r[3]):
            if row[3] <= day:
                latest[row[0]] = row
        result.append(
            [
                [key, row[4]]
                for key, row in sorted(latest.items())
                if policy.eligible(row, day, data["gap"])
            ]
        )
    return result


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
