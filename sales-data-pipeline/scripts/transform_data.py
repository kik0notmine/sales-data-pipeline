from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "cleaned_sales_data.csv"


def transform_sales_data() -> pd.DataFrame:
    df = pd.read_csv(PROCESSED_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"])

    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["month_name"] = df["order_date"].dt.month_name()
    df["avg_price_per_item"] = (df["total_price"] / df["quantity"]).round(2)

    df.to_csv(PROCESSED_PATH, index=False)
    print(f"Transformed data saved to: {PROCESSED_PATH}")
    return df


if __name__ == "__main__":
    transform_sales_data()
