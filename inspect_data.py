import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")

for file in DATA_DIR.glob("*.csv"):
    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print(f"FILE: {file.name}")
    print("=" * 60)

    print("\nShape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())