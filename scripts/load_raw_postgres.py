import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

base_dir = Path("/opt/airflow") if Path("/opt/airflow").exists() else Path(__file__).resolve().parent.parent
parquet_path = base_dir / "data/processed/fleet_maintenance_prepared.parquet"
df = pd.read_parquet(parquet_path)

host = os.getenv("DB_HOST", "postgres" if Path("/opt/airflow").exists() else "localhost")
engine = create_engine(f"postgresql+psycopg2://postgres:adminadmin@{host}:5432/fleet_bi_db")

df.to_sql(
    name="fleet_maintenance_raw",
    con=engine,
    schema="raw",
    if_exists="replace",
    index=False,
    chunksize=10_000,
    method="multi",
)

print("Loaded rows into raw.fleet_maintenance_raw:", len(df))