from pathlib import Path

import pandas as pd


def main():
    Path("output").mkdir(exist_ok=True)
    df = pd.read_csv("seed_data/customer_cdc.csv", parse_dates=["event_ts"])
    latest = df.sort_values(["customer_id", "event_ts", "event_sequence"]).drop_duplicates(
        "customer_id", keep="last"
    )
    latest.loc[latest.event_type != "delete", ["customer_id", "name", "status"]].to_parquet(
        "output/customer_dimension.parquet", index=False
    )


if __name__ == "__main__":
    main()
