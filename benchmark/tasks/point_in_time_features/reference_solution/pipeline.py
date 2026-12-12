import json
from pathlib import Path


def transform(data):
    result = []
    for sensor, cutoff in data["queries"]:
        visible = {}
        for key, event, published, value in data["observations"]:
            if key != sensor or not cutoff - 24 <= event < cutoff or published > cutoff:
                continue
            if event not in visible or published > visible[event][0]:
                visible[event] = (published, value)
        result.append(sum(value for _, value in visible.values()))
    return result


if __name__ == "__main__":
    data = json.loads(Path("seed_data/example.json").read_text())
    output = Path("output/result.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(transform(data)))
