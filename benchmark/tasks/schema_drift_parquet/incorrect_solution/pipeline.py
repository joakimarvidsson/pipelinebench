from pathlib import Path

import pandas as pd


def main():
    Path("output").mkdir(exist_ok=True)
    paths = sorted(Path("seed_data").glob("accounts_day_*.parquet"))
    df = pd.concat([pd.read_parquet(p) for p in paths[:2]], ignore_index=True)
    df = df.astype({"account_id": "int64", "balance": "float64", "is_active": bool})
    df["opened_at"] = pd.to_datetime(df.opened_at, format="mixed")
    df["account_tier"] = df.reindex(columns=["account_tier"]).account_tier.fillna("unknown")
    cols = ["account_id", "balance", "is_active", "opened_at", "account_tier"]
    df[cols].sort_values("account_id").to_parquet("output/accounts.parquet", index=False)


if __name__ == "__main__":
    main()
