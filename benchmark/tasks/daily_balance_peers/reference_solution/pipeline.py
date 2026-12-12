import json
from pathlib import Path


def transform(data):
    import duckdb
    import pandas as pd

    with duckdb.connect() as db:
        db.register("events", pd.DataFrame(data, columns=["account", "dt", "delta"]))
        rows = db.execute("""SELECT account,dt,sum(sum(delta)) OVER
    (PARTITION BY account ORDER BY dt ROWS UNBOUNDED PRECEDING)
    FROM events GROUP BY account,dt ORDER BY account,dt""").fetchall()
        return [list(row) for row in rows]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
