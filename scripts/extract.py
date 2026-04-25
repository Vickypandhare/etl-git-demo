import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sales.csv"

def extract_data():
    df = pd.read_csv(DATA_PATH)
    print("Extracted Data:")
    print(df)
    return df
