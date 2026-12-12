import shutil
from pathlib import Path

import pandas as pd
from starter.pipeline import main


def test_changed_input(tmp_path, monkeypatch):
    shutil.copytree("seed_data", tmp_path / "seed_data")
    monkeypatch.chdir(tmp_path)
    with Path("seed_data/attribution.csv").open("a") as f:
        f.write("\n1002,offline,2024-03-30T07:00:00,5\n")
    main()
    assert pd.read_parquet("output/order_revenue.parquet").channel.iloc[:3].tolist() == [
        "email",
        "offline",
        "affiliate",
    ]
