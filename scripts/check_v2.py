from pathlib import Path
import pandas as pd

csv_path = Path("data/raw/logistics_predictive_maintenanceV2.csv")
df = pd.read_csv(csv_path)

print("Unique Vehicle_ID:", df["Vehicle_ID"].nunique())
print("\nLast_Maintenance_Date sample & min/max:")
print(df["Last_Maintenance_Date"].head(5))
print("Min:", df["Last_Maintenance_Date"].min(), "Max:", df["Last_Maintenance_Date"].max())

for col in ["Maintenance_Required", "Maintenance_Severity", "Maintenance_Type", "Data_Split"]:
    if col in df.columns:
        print(f"\nValue counts for {col}:")
        print(df[col].value_counts(dropna=False))