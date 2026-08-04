import os
import matplotlib.pyplot as plt
from src.utils.utils import load_data

os.makedirs("assets", exist_ok=True)

df = load_data()

skills = (
    df["description_tokens"]
    .dropna()
    .astype(str)
    .str.replace("[", "", regex=False)
    .str.replace("]", "", regex=False)
    .str.replace("'", "", regex=False)
    .str.lower()
    .str.split(",")
    .explode()
    .str.strip()
)

top_skills = skills.value_counts().head(10)

plt.figure(figsize=(10,5))
plt.bar(top_skills.index, top_skills.values)
plt.xticks(rotation=45)
plt.title("Top 10 In-Demand Skills")
plt.tight_layout()
plt.savefig("assets/top_skills.png")
plt.close()

companies = df["company_name"].value_counts().head(10)

plt.figure(figsize=(10,5))
plt.bar(companies.index, companies.values)
plt.xticks(rotation=70)
plt.title("Top Hiring Companies")
plt.tight_layout()
plt.savefig("assets/top_companies.png")
plt.close()

salary = df["salary_standardized"].dropna()

plt.figure(figsize=(10,5))
plt.hist(salary, bins=30)
plt.title("Salary Distribution")
plt.tight_layout()
plt.savefig("assets/salary_distribution.png")
plt.close()

print("✅ Charts Generated Successfully")