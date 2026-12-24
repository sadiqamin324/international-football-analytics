import pandas as pd
from pathlib import Path

INPUT_FILE = Path("data/goalscorers.csv")
OUTPUT_FILE = Path("transformed/goalscorers_clean.csv")

df = pd.read_csv(INPUT_FILE)

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Extract year and decade
df["year"] = df["date"].dt.year
df["decade"] = (df["year"] // 10) * 10

# Handle boolean columns
df["own_goal"] = df["own_goal"].fillna(False).astype(bool)
df["penalty"] = df["penalty"].fillna(False).astype(bool)

# Create goal type
df["goal_type"] = "Regular Goal"
df.loc[df["own_goal"], "goal_type"] = "Own Goal"
df.loc[df["penalty"], "goal_type"] = "Penalty"

# Save transformed data
df.to_csv(OUTPUT_FILE, index=False)

print("Transformation completed.")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nMissing values:")
print(df.isnull().sum())

print("\nGoal type distribution:")
print(df["goal_type"].value_counts())

print("\nSaved to:", OUTPUT_FILE)