
import pandas as pd
from pathlib import Path

# File paths
INPUT_FILE = Path("data/results.csv")
OUTPUT_FILE = Path("transformed/results_clean.csv")

# Load data
df = pd.read_csv(INPUT_FILE)

# 1. Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 2. Calculate total goals
df["total_goals"] = df["home_score"] + df["away_score"]

# 3. Calculate goal difference
df["goal_difference"] = abs(df["home_score"] - df["away_score"])

# 4. Determine match result
df["match_result"] = "Draw"

df.loc[df["home_score"] > df["away_score"], "match_result"] = "Home Win"
df.loc[df["home_score"] < df["away_score"], "match_result"] = "Away Win"

# 5. Determine winning team
df["winning_team"] = "Draw"

df.loc[df["home_score"] > df["away_score"], "winning_team"] = df["home_team"]
df.loc[df["home_score"] < df["away_score"], "winning_team"] = df["away_team"]

# 6. Extract year
df["year"] = df["date"].dt.year

# 7. Extract decade
df["decade"] = (df["year"] // 10) * 10

# 8. Save transformed data
df.to_csv(OUTPUT_FILE, index=False)

# 9. Display summary
print("Transformation completed.")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nNew columns:")
print(["total_goals", "goal_difference", "match_result",
       "winning_team", "year", "decade"])

print("\nMatch result distribution:")
print(df["match_result"].value_counts())

print("\nSaved to:", OUTPUT_FILE)
