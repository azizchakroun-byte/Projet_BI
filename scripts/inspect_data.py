from pathlib import Path
import pandas as pd

csv_files = sorted(Path("data/raw").glob("*.csv"))

for csv_path in csv_files:
    df = pd.read_csv(csv_path)
    print("=" * 60)
    print("File:", csv_path.name)
    print("Shape (rows, columns):", df.shape)
    print("\nColumns & dtypes:")
    print(df.dtypes)
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nFirst 3 rows:")
    print(df.head(3))