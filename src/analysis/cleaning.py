import pandas as pd

# ============================
# Load Dataset
# ============================

def load_data(filepath):
    return pd.read_csv(filepath)


# ============================
# Remove Unwanted Columns
# ============================

def remove_unwanted_columns(df):

    columns = [
        "Unnamed: 0",
        "index",
        "thumbnail",
        "commute_time"
    ]

    return df.drop(columns=columns)


# ============================
# Remove Duplicate Rows
# ============================

def remove_duplicates(df):
    return df.drop_duplicates()


# ============================
# Save Dataset
# ============================

def save_dataset(df, filepath):
    df.to_csv(filepath, index=False)


# ============================
# Main
# ============================

def main():

    print("=" * 60)
    print("JOBPULSE AI - DATA CLEANING")
    print("=" * 60)

    df = load_data("data/gsearch_jobs.csv")

    print(f"\nOriginal Shape : {df.shape}")

    df = remove_unwanted_columns(df)

    print(f"After Removing Columns : {df.shape}")

    df = remove_duplicates(df)

    print(f"After Removing Duplicates : {df.shape}")

    save_dataset(df, "data/cleaned_jobs.csv")

    print("\n✅ cleaned_jobs.csv created successfully")


if __name__ == "__main__":
    main()