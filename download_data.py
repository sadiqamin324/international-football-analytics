
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

BASE_URL = "https://raw.githubusercontent.com/martj42/international_results/master"

FILES = [
    "results.csv",
    "goalscorers.csv",
    "shootouts.csv",
    "former_names.csv"
]

for filename in FILES:
    url = f"{BASE_URL}/{filename}"
    destination = DATA_DIR / filename

    try:
        df = pd.read_csv(url)
        df.to_csv(destination, index=False)
        print(f"SUCCESS: {filename} | Rows: {len(df)}")
    except Exception as e:
        print(f"FAILED: {filename} | {e}")

print("Download process completed.")
