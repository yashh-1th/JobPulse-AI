import pandas as pd

DATA_PATH = "data/cleaned_jobs.csv"


def load_data():
    """
    Load cleaned dataset.
    """
    return pd.read_csv(DATA_PATH)


def save_csv(df, filename):
    """
    Save dataframe into data folder.
    """
    df.to_csv(f"data/{filename}", index=False)