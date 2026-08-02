import pandas as pd

print("=" * 60)
print("JOBPULSE AI - MARKET ANALYSIS")
print("=" * 60)

df = pd.read_csv("data/cleaned_jobs.csv")

# -------------------------------
# Top Hiring Companies
# -------------------------------

companies = (
    df["company_name"]
    .value_counts()
    .head(20)
    .reset_index()
)

companies.columns = ["Company", "Job Postings"]

print("\nTop Hiring Companies\n")
print(companies)

companies.to_csv(
    "data/top_companies.csv",
    index=False
)

# -------------------------------
# Top Locations
# -------------------------------

locations = (
    df["location"]
    .value_counts()
    .head(20)
    .reset_index()
)

locations.columns = ["Location", "Job Postings"]

print("\nTop Hiring Locations\n")
print(locations)

locations.to_csv(
    "data/top_locations.csv",
    index=False
)

print("\n✅ Analysis Completed")