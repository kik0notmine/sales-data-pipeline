# Sales Data Pipeline

Mini ETL project for Data Engineer practice.

## Workflow
1. Read raw sales CSV
2. Clean and validate data with Pandas
3. Transform columns for analysis
4. Load processed data into MySQL
5. Run SQL analysis queries

## Project Structure
```text
sales-data-pipeline/
├─ data/
│  ├─ raw/sales_data.csv
│  └─ processed/cleaned_sales_data.csv
├─ scripts/
│  ├─ clean_data.py
│  ├─ transform_data.py
│  ├─ load_to_mysql.py
│  └─ analysis_queries.sql
├─ requirements.txt
└─ README.md
```

## How to Run
```bash
pip install -r requirements.txt
python scripts/clean_data.py
python scripts/transform_data.py
python scripts/load_to_mysql.py
```

## Database Setup
Create the database/table by running `scripts/analysis_queries.sql` first.

## Skills Shown
- Python
- Pandas
- Data Cleaning
- ETL basics
- MySQL
- SQL analysis
