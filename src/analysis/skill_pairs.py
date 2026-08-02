import pandas as pd
import ast
from itertools import combinations
from collections import Counter

print("=" * 60)
print("JOBPULSE AI - SKILL PAIRS")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/cleaned_jobs.csv")

pair_counter = Counter()

for tokens in df["description_tokens"]:

    if pd.isna(tokens):
        continue

    try:
        skills = ast.literal_eval(tokens)

        if not isinstance(skills, list):
            continue

        # remove duplicate skills in same job
        skills = sorted(set(skills))

        # create all possible pairs
        for pair in combinations(skills, 2):
            pair_counter[pair] += 1

    except:
        continue

pairs_df = pd.DataFrame(
    pair_counter.items(),
    columns=["Skill Pair", "Count"]
)

pairs_df = pairs_df.sort_values(
    by="Count",
    ascending=False
)

print("\nTop 20 Skill Pairs\n")
print(pairs_df.head(20))

pairs_df.to_csv(
    "data/skill_pairs.csv",
    index=False
)

print("\n✅ skill_pairs.csv created successfully")