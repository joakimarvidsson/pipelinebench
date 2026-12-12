import json
from pathlib import Path


def transform(data):
    latest = {}
    for start, rev, plan in data:
        if start not in latest or rev > latest[start][0]:
            latest[start] = (rev, plan)
    rows = []
    previous = None
    for start, (_, plan) in sorted(latest.items()):
        if plan == previous:
            continue
        if previous is not None:
            rows[-1][1] = start
        if plan is not None:
            rows.append([start, None, plan])
        previous = plan
    return rows


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
