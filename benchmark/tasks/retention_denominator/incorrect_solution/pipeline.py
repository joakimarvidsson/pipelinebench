import json
from pathlib import Path


def transform(data):
    import duckdb
    import pandas as pd

    with duckdb.connect() as db:
        db.register("events", pd.DataFrame(data, columns=["uid", "cohort", "activity"]))
        rows = db.execute("""SELECT cohort, count(distinct uid),
    count(distinct uid) FILTER (WHERE activity=cohort+1)
    FROM events WHERE activity IS NOT NULL GROUP BY cohort ORDER BY cohort""").fetchall()
        return [list(row) for row in rows]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
