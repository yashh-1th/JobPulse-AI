import pandas as pd

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("data/gsearch_jobs.csv")

print("=" * 70)
print("JOBPULSE AI - EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# ==========================
# Basic Information
# ==========================

print(f"\nTotal Rows      : {df.shape[0]:,}")
print(f"Total Columns   : {df.shape[1]}")

print("\nColumn Names")
print("-" * 70)

for column in df.columns:
    print(column)

# ==========================
# Data Types
# ==========================

print("\nData Types")
print("-" * 70)

print(df.dtypes)

# ==========================
# Missing Values
# ==========================

print("\nMissing Values")
print("-" * 70)

missing = df.isnull().sum()

for col, value in missing.items():
    if value > 0:
        print(f"{col:25} : {value}")

# ==========================
# Duplicate Rows
# ==========================

print("\nDuplicate Rows")
print("-" * 70)

print(df.duplicated().sum())

# ==========================
# Memory Usage
# ==========================

memory = df.memory_usage(deep=True).sum() / 1024**2

print("\nMemory Usage")
print("-" * 70)

print(f"{memory:.2f} MB")