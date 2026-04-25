from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data

def run_pipeline():
    df = extract_data()
    transformed = transform_data(df)
    load_data(transformed)

if __name__ == "__main__":
    run_pipeline()
