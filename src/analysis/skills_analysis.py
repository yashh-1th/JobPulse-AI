import pandas as pd
from collections import Counter
import ast

print("=" * 60)
print("JOBPULSE AI - SKILL ANALYSIS")
print("=" * 60)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_jobs.csv")

# Counter to store skill frequencies
skill_counter = Counter()

# Loop through every job
for tokens in df["description_tokens"]:

    # Skip missing values
    if pd.isna(tokens):
        continue

    try:
        skills = ast.literal_eval(tokens)

        if isinstance(skills, list):
            skill_counter.update(skills)

    except:
        continue

# Convert to DataFrame
skills_df = pd.DataFrame(
    skill_counter.items(),
    columns=["Skill", "Count"]
)

# Sort
skills_df = skills_df.sort_values(
    by="Count",
    ascending=False
)

print("\nTop 20 Skills\n")
print(skills_df.head(20))

# Save
skills_df.to_csv(
    "data/skills_frequency.csv",
    index=False
)

print("\n✅ skills_frequency.csv created successfully")