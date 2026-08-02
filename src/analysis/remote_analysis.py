import pandas as pd

print("=" * 60)
print("JOBPULSE AI - REMOTE WORK ANALYSIS")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/cleaned_jobs.csv")

# Fill missing values
df["work_from_home"] = df["work_from_home"].fillna(False)

# Count Remote vs Onsite
remote_summary = (
    df["work_from_home"]
    .value_counts()
    .rename_axis("Work_Mode")
    .reset_index(name="Jobs")
)

print("\nRemote Work Summary\n")
print(remote_summary)

# Percentage
total_jobs = len(df)
remote_jobs = (df["work_from_home"] == True).sum()

print("\nTotal Jobs :", total_jobs)
print("Remote Jobs:", remote_jobs)
print("Remote Percentage: {:.2f}%".format(remote_jobs / total_jobs * 100))

# Save CSV
remote_summary.to_csv("data/remote_summary.csv", index=False)

print("\n✅ remote_summary.csv created successfully")