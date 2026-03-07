from pathlib import Path
import os
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "cleaned_sales_data.csv"

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "your_password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "sales_pipeline_db")


def load_to_mysql() -> None:
    df = pd.read_csv(PROCESSED_PATH)

    engine = create_engine(
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    df.to_sql("sales", con=engine, if_exists="append", index=False)
    print("Data loaded into MySQL successfully.")


if __name__ == "__main__":
    load_to_mysql()
