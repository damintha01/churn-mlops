import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def load_data(path: str) -> pd.DataFrame:
    try:
        df=pd.read_csv(path)
        logging.info(f"Data loaded successfully from {path}")
        logging.info(f"Data shape: {df.shape}")
        return df
    except Exception as e:
        logging.error(f"Error loading data from {path}: {e}")
        raise e
    
def main():
    data_path = "../data/raw/churn.csv"
    df = load_data(data_path)

if __name__ == "__main__":
    main()