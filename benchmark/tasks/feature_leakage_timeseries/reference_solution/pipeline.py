import json
from pathlib import Path

import pandas as pd


def main():
    Path("output").mkdir(exist_ok=True)
    df = pd.read_csv("seed_data/daily_sales.csv", parse_dates=["date"]).sort_values(
        ["date", "store_id"]
    )
    df["rolling_sales_3"] = df.groupby("store_id").sales.transform(
        lambda s: s.shift().rolling(3, min_periods=1).mean()
    )
    mask = df.date.isin(df.date.unique()[-3:])
    df["split"] = mask.map({True: "validation", False: "train"})
    df.to_parquet("output/features.parquet", index=False)
    mae = (df.sales - df.rolling_sales_3)[mask].abs().mean()
    Path("output/metrics.json").write_text(
        json.dumps({"validation_rows": int(mask.sum()), "mae_baseline": mae})
    )


if __name__ == "__main__":
    main()
