from pathlib import Path

OUTPUT_PATH = Path(__file__).resolve().parents[1] / "data" / "output.csv"

def load_data(df):
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Data loaded to {OUTPUT_PATH}")
