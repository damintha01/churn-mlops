import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def validate_schema(df: pd.DataFrame, required_columns: list):
    missing_cols = set(required_columns) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

def validate_duplicates(df: pd.DataFrame):
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        raise ValueError(f"Found {dup_count} duplicate rows")

def main():
    df = pd.read_csv("data/raw/churn.csv")
    validate_schema(df, ["gender", "SeniorCitizen", "tenure", "churn"])
    validate_duplicates(df)
    logging.info("Data validation passed")

if __name__ == "__main__":
    main()
