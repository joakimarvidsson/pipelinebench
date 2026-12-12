import shutil
from pathlib import Path

import pandas as pd
from starter.pipeline import main


def test_changed_input(tmp_path, monkeypatch):
    shutil.copytree("seed_data", tmp_path / "seed_data")
    monkeypatch.chdir(tmp_path)
    file = Path("seed_data/daily_sales.csv")
    df = pd.read_csv(file)
    other = df.assign(store_id=2, sales=42)
    pd.concat([df, other]).iloc[::-1].to_csv(file, index=False)
    main()
    out = pd.read_parquet("output/features.parquet")
    assert out["split"].eq("validation").sum() == 6
    values = out.loc[out.store_id == 2, "rolling_sales_3"]
    assert pd.isna(values.iloc[0]) and values.iloc[1:].eq(42).all()
    import json

    assert json.loads(Path("output/metrics.json").read_text())["validation_rows"] == 6
