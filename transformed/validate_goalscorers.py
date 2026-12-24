import pandas as pd

df = pd.read_csv("transformed/goalscorers_clean.csv")

print("Total rows:", len(df))

print("\nDuplicate rows:", df.duplicated().sum())

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nGoal type counts:")
print(df["goal_type"].value_counts())

print("\nOwn goal count:", df["own_goal"].sum())
print("Penalty count:", df["penalty"].sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample records:")
print(df.head())