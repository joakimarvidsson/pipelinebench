import json
from pathlib import Path


def transform(data):
    state = data["state"].copy()
    seen = set()
    for event, changes in data["patches"]:
        if event in seen:
            continue
        seen.add(event)
        for key, value in changes.items():
            if value is None:
                state.pop(key, None)
            else:
                state[key] = value
    return state


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
