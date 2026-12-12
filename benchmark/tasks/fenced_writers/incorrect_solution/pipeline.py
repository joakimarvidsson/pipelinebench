import json
from pathlib import Path


def transform(data):
    lease = 0
    expiry = None
    seen = set()
    out = []
    for t, op, token, arg in data:
        if op == "claim":
            ok = (expiry is None or t >= expiry) and token > lease
            if ok:
                lease, expiry, seen = token, t + arg, set()
        else:
            ok = token == lease and t < expiry and arg not in seen
            if ok:
                seen.add(arg)
        out.append(ok)
    return out


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
