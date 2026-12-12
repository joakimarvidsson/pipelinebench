import json
from pathlib import Path


def transform(data):
    from collections import Counter
    from itertools import groupby

    counts = Counter()
    sums = Counter()
    out = [None] * len(data)

    def clock(pair):
        return pair[1][1]

    for _, group in groupby(sorted(enumerate(data), key=clock), key=clock):
        batch = list(group)
        for i, (key, _, _) in batch:
            out[i] = round((sums[key] + 1) / (counts[key] + 2), 6)
        for _, (key, _, y) in batch:
            counts[key] += 1
            sums[key] += y
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
