from src.utils.utils import load_data

df = load_data()

skills = (
    df["description_tokens"]
    .dropna()
    .astype(str)
    .str.replace("[","",regex=False)
    .str.replace("]","",regex=False)
    .str.replace("'","",regex=False)
    .str.lower()
    .str.split(",")
    .explode()
    .str.strip()
)

market_skills = list(skills.value_counts().index)

print("="*60)
print("JOBPULSE AI - RESUME PARSER")
print("="*60)

text = input("\nPaste Resume / Job Description:\n\n").lower()

found=[]

for skill in market_skills:
    if skill in text:
        found.append(skill)

print("\nDetected Skills\n")

for s in sorted(set(found)):
    print("✅",s)