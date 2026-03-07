from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "raw" / "sales_data.csv"
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "cleaned_sales_data.csv"


def clean_sales_data() -> pd.DataFrame:
    df = pd.read_csv(RAW_PATH)

    print("Raw rows:", len(df))

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id"])
    df["customer_name"] = df["customer_name"].fillna("Unknown")

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    df = df.dropna(subset=["order_date", "quantity", "unit_price"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]

    df["total_price"] = df["quantity"] * df["unit_price"]
    df["order_id"] = df["order_id"].astype(int)
    df["quantity"] = df["quantity"].astype(int)

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)

    print("Cleaned rows:", len(df))
    print(f"Saved cleaned file to: {PROCESSED_PATH}")
    return df


if __name__ == "__main__":
    clean_sales_data()
