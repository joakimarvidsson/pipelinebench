import json
import sys

import policy


def resolve(aliases, source, day):
    seen = set()
    while source not in seen:
        seen.add(source)
        choices = policy.destinations(aliases, source, day)
        if not choices:
            return source
        if len(choices) > 1:
            return None
        source = min(choices)
    return None


def run(data):
    return [resolve(data["aliases"], source, day) for source, day in data["events"]]


if __name__ == "__main__":
    json.dump(run(json.load(sys.stdin)), sys.stdout)
