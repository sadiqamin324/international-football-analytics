import pandas as pd
from pathlib import Path

BASE = Path("transformed")

# Load transformed datasets
results = pd.read_csv(BASE / "results_clean.csv")
goals = pd.read_csv(BASE / "goalscorers_clean.csv")
shootouts = pd.read_csv(BASE / "shootouts_clean.csv")

def create_match_key(df):
    df["date"] = pd.to_datetime(df["date"])

    for col in ["home_team", "away_team"]:
        df[col] = df[col].astype(str).str.strip()

    df["MatchKey"] = (
        df["date"].dt.strftime("%Y-%m-%d")
        + "|"
        + df["home_team"]
        + "|"
        + df["away_team"]
    )

    return df

# Create keys
results = create_match_key(results)
goals = create_match_key(goals)
shootouts = create_match_key(shootouts)

# Check match key uniqueness in results
print("RESULTS")
print("Total rows:", len(results))
print("Unique match keys:", results["MatchKey"].nunique())
print("Duplicate match keys:", results["MatchKey"].duplicated().sum())

# Check whether related records match a result
result_keys = set(results["MatchKey"])

print("\nGOALSCORERS")
print("Total rows:", len(goals))
print("Unmatched records:", (~goals["MatchKey"].isin(result_keys)).sum())

print("\nSHOOTOUTS")
print("Total rows:", len(shootouts))
print("Unmatched records:", (~shootouts["MatchKey"].isin(result_keys)).sum())

# Save model-ready datasets
results.to_csv(BASE / "results_powerbi.csv", index=False)
goals.to_csv(BASE / "goalscorers_powerbi.csv", index=False)
shootouts.to_csv(BASE / "shootouts_powerbi.csv", index=False)

print("\nPower BI datasets saved successfully.")