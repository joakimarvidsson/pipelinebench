import json
from pathlib import Path


def transform(data):
    import duckdb
    import pandas as pd

    with duckdb.connect() as db:
        db.register("events", pd.DataFrame(data, columns=["invoice", "amount"]))
        rows = db.execute("""SELECT invoice, count(nullif(amount,0)), coalesce(sum(amount),0)
    FROM events GROUP BY invoice ORDER BY invoice""").fetchall()
        return [list(row) for row in rows]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
