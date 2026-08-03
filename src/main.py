import pandas as pd

# Load dataset
df = pd.read_csv("data/gsearch_jobs.csv")

# Basic information
print("=" * 50)
print("JOBPULSE DATASET LOADED")
print("=" * 50)

print(f"\nRows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())
