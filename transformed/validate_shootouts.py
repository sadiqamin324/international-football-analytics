import pandas as pd

df = pd.read_csv("transformed/shootouts_clean.csv")

print("Total rows:", len(df))
print("\nDuplicate rows:", df.duplicated().sum())

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nWinner count:", df["winner"].nunique())
print("Loser count:", df["loser"].nunique())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample records:")
print(df.head())