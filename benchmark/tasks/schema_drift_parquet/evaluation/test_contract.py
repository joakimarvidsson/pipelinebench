import shutil

import pandas as pd
from starter.pipeline import main


def test_changed_input(tmp_path, monkeypatch):
    shutil.copytree("seed_data", tmp_path / "seed_data")
    monkeypatch.chdir(tmp_path)
    pd.DataFrame(
        [dict(account_id="106", balance="10.25", opened_at="2024-02-18", is_active=False)]
    ).to_parquet("seed_data/accounts_day_3.parquet")
    main()
    df = pd.read_parquet("output/accounts.parquet")
    assert df.account_id.tolist() == [101, 102, 103, 104, 106]
    assert df.account_tier.iloc[-1] == "unknown" and df.balance.iloc[-1] == 10.25
