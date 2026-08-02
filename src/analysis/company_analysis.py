from src.utils.utils import load_data, save_csv

print("=" * 60)
print("JOBPULSE AI - COMPANY ANALYSIS")
print("=" * 60)

# Load dataset
df = load_data()

# Remove missing company names
df = df.dropna(subset=["company_name"])

# Clean spaces
df["company_name"] = df["company_name"].str.strip()

# Top 20 companies
company_summary = (
    df["company_name"]
    .value_counts()
    .head(20)
    .rename_axis("Company")
    .reset_index(name="Jobs")
)

print("\nTop Hiring Companies\n")
print(company_summary)

save_csv(company_summary, "company_summary.csv")

print("\n✅ company_summary.csv created successfully")