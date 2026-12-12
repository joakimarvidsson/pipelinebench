import json
from pathlib import Path


def transform(data):
    waves = []
    done = set()
    while True:
        ready = sorted(k for k, v in data.items() if k not in done and (set(v) & set(data)) <= done)
        if not ready:
            break
        waves.append(ready)
        done.update(ready)
    return {"waves": waves, "blocked": sorted(set(data) - done)}


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
