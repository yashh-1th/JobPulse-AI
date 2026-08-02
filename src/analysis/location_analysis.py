import pandas as pd

print("=" * 60)
print("JOBPULSE AI - LOCATION ANALYSIS")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/cleaned_jobs.csv")

# Remove missing locations
df = df.dropna(subset=["location"])

# Clean spaces
df["location"] = df["location"].str.strip()

# Top 20 Locations
location_summary = (
    df["location"]
    .value_counts()
    .head(20)
    .rename_axis("Location")
    .reset_index(name="Jobs")
)

print("\nTop 20 Hiring Locations\n")
print(location_summary)

# Save CSV
location_summary.to_csv("data/location_summary.csv", index=False)

print("\n✅ location_summary.csv created successfully")