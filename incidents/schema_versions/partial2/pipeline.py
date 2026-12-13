import json
import sys

import policy


def run(data):
    accepted = []
    rejected = []
    for i, row in enumerate(data["rows"]):
        issue = policy.issue(row)
        if not issue:
            key = row.get("id", row.get("key"))
            micros = row.get("micros", row.get("millis", 0) * 1000)
            if row.get("key", key) != key or ("millis" in row and row["millis"] != micros // 1000):
                issue = "conflict"
            else:
                accepted.append([key, micros])
        if issue:
            rejected.append([i, issue])
    return [accepted, rejected]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
