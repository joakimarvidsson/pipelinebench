import shutil
from pathlib import Path

import pandas as pd
from starter.pipeline import main


def test_changed_input(tmp_path, monkeypatch):
    shutil.copytree("seed_data", tmp_path / "seed_data")
    monkeypatch.chdir(tmp_path)
    with Path("seed_data/customer_cdc.csv").open("a") as f:
        f.write("\ne9,1,update,2024-03-02T09:00:00,7,Alice,gold\n")
        f.write("e10,1,delete,2024-03-02T09:00:00,6,Alice,gold\n")
    main()
    df = pd.read_parquet("output/customer_dimension.parquet")
    assert df.customer_id.tolist() == [1, 3] and df.status.tolist() == ["gold", "gold"]
