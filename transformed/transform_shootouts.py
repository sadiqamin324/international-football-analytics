import pandas as pd
from pathlib import Path

INPUT_FILE = Path("data/shootouts.csv")
OUTPUT_FILE = Path("transformed/shootouts_clean.csv")

df = pd.read_csv(INPUT_FILE)

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Extract year and decade
df["year"] = df["date"].dt.year
df["decade"] = (df["year"] // 10) * 10

# Identify the losing team
df["loser"] = "Unknown"

df.loc[df["winner"] == df["home_team"], "loser"] = df["away_team"]
df.loc[df["winner"] == df["away_team"], "loser"] = df["home_team"]

# Save transformed data
df.to_csv(OUTPUT_FILE, index=False)

print("Transformation completed.")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nMissing values:")
print(df.isnull().sum())

print("\nWinner distribution:")
print(df["winner"].value_counts().head(10))

print("\nSaved to:", OUTPUT_FILE)