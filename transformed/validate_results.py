import pandas as pd

df = pd.read_csv("transformed/results_clean.csv")

print("Total rows:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nTotal goals:")
print("Minimum:", df["total_goals"].min())
print("Maximum:", df["total_goals"].max())

print("\nMatch result counts:")
print(df["match_result"].value_counts())

print("\nSample records:")
print(df.head())