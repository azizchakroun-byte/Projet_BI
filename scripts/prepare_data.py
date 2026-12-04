from pathlib import Path
import pandas as pd

raw_path = Path("data/raw/logistics_predictive_maintenanceV2.csv")
out_dir = Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "fleet_maintenance_prepared.parquet"

df = pd.read_csv(raw_path)

# Parse Last_Maintenance_Date cleanly
df["Last_Maintenance_Date"] = pd.to_datetime(
    df["Last_Maintenance_Date"], format="%Y-%m-%d", errors="raise"
)

# Basic sanity checks
assert len(df) == 250_000, f"Expected 250,000 rows, got {len(df)}"
assert df["Vehicle_ID"].nunique() == 250_000, "Expected unique Vehicle_ID per row"
assert df.isna().sum().sum() == 0, "Unexpected missing values found"

# Clean string whitespace on object columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

df.to_parquet(out_path, index=False)

print("Saved:", out_path)
print("Shape:", df.shape)
print("Last_Maintenance_Date dtype:", df["Last_Maintenance_Date"].dtype)