import shutil
from pathlib import Path

import pandas as pd
from starter.pipeline import main


def test_changed_input(tmp_path, monkeypatch):
    shutil.copytree("seed_data", tmp_path / "seed_data")
    monkeypatch.chdir(tmp_path)
    Path("seed_data/customers_2024_03.csv").write_text(
        "customer-id,name,signup-date,lifetime-value,email\n"
        "9,Sam,2023/01/01,24,sam@example.org\n"
        "9,Sam,not-a-date,999,\n"
    )
    main()
    row = pd.read_parquet("output/customers.parquet").set_index("customer_id").loc[9]
    assert row.lifetime_value == 24 and row.email == "sam@example.org"
