import matplotlib.pyplot as plt
from src.utils.utils import load_data

df = load_data()

# Top 10 Skills
skills = (
    df["description_tokens"]
    .dropna()
    .astype(str)
    .str.replace("[", "", regex=False)
    .str.replace("]", "", regex=False)
    .str.replace("'", "", regex=False)
    .str.split(",")
    .explode()
    .str.strip()
)

top_skills = skills.value_counts().head(10)

plt.figure(figsize=(10,6))
plt.bar(top_skills.index, top_skills.values)
plt.xticks(rotation=45)
plt.title("Top 10 Skills in Data Analyst Jobs")
plt.xlabel("Skills")
plt.ylabel("Job Count")
plt.tight_layout()

plt.savefig("assets/skills_chart.png")

print("✅ skills_chart.png created")