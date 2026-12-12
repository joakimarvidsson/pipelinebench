import json
from pathlib import Path


def transform(data):
    import duckdb
    import pandas as pd

    with duckdb.connect() as db:
        db.register("events", pd.DataFrame(data, columns=["machine", "lo", "hi"]))
        rows = db.execute("""WITH ordered AS (
        SELECT *,max(hi) OVER (PARTITION BY machine ORDER BY lo,hi
            ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS frontier
        FROM (SELECT DISTINCT * FROM events)
    ), islands AS (
        SELECT *,sum(CASE WHEN lo >= frontier THEN 1 ELSE 0 END)
        OVER (PARTITION BY machine ORDER BY lo,hi) AS grp FROM ordered
    )
    SELECT machine,min(lo),max(hi) FROM islands GROUP BY machine,grp ORDER BY 1,2""").fetchall()
        return [list(row) for row in rows]


if __name__ == "__main__":
    out = Path("output/result.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(transform(json.loads(Path("seed_data/example.json").read_text()))))
