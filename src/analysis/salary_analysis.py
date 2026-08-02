import pandas as pd

print("=" * 60)
print("JOBPULSE AI - SALARY ANALYSIS")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/cleaned_jobs.csv")

# Keep only rows where salary exists
salary_df = df.dropna(subset=["salary_standardized"])

print(f"\nJobs with Salary Data : {len(salary_df):,}")

print("\nOverall Salary Statistics")
print("-" * 60)

print(f"Average Salary : ${salary_df['salary_standardized'].mean():,.0f}")
print(f"Median Salary  : ${salary_df['salary_standardized'].median():,.0f}")
print(f"Minimum Salary : ${salary_df['salary_standardized'].min():,.0f}")
print(f"Maximum Salary : ${salary_df['salary_standardized'].max():,.0f}")

# Top companies by average salary
top_salary = (
    salary_df.groupby("company_name")["salary_standardized"]
    .mean()
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

top_salary.columns = ["Company", "Average Salary"]

print("\nTop 20 Companies by Average Salary")
print(top_salary)

top_salary.to_csv(
    "data/top_salary_companies.csv",
    index=False
)

print("\n✅ Salary analysis completed.")