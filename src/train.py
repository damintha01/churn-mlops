# src/train.py

from data_load import load_data
from data_validation import validate_data
from features import build_features

def main():
    df = load_data("../data/raw/churn.csv")
    validate_data(df)
    df = build_features(df)
    print("Training step comes next...")

if __name__ == "__main__":
    main()
