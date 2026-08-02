from src.utils.utils import load_data

print("=" * 60)
print("JOBPULSE AI - JOB MATCH SCORE")
print("=" * 60)

df = load_data()

# Most demanded skills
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

top_skills = skills.value_counts()
skill_info = {
    "sql": {
        "importance": "⭐⭐⭐⭐⭐ High",
        "difficulty": "🟢 Easy",
        "time": "2-3 Weeks",
        "description": "Used to query and analyze data in almost every company."
    },
    "excel": {
        "importance": "⭐⭐⭐⭐⭐ High",
        "difficulty": "🟢 Easy",
        "time": "1-2 Weeks",
        "description": "Used for reporting, dashboards and business analysis."
    },
    "python": {
        "importance": "⭐⭐⭐⭐⭐ High",
        "difficulty": "🟡 Medium",
        "time": "Already Known",
        "description": "Automation, analysis and machine learning."
    },
    "power_bi": {
        "importance": "⭐⭐⭐⭐ High",
        "difficulty": "🟡 Medium",
        "time": "2 Weeks",
        "description": "Used to build interactive dashboards."
    },
    "tableau": {
        "importance": "⭐⭐⭐⭐ High",
        "difficulty": "🟢 Easy",
        "time": "1 Week",
        "description": "Popular visualization tool."
    },
    "statistics": {
        "importance": "⭐⭐⭐⭐ High",
        "difficulty": "🟡 Medium",
        "time": "2 Weeks",
        "description": "Helps understand patterns and trends."
    },
    "r": {
        "importance": "⭐⭐⭐ Medium",
        "difficulty": "🟡 Medium",
        "time": "2 Weeks",
        "description": "Used in analytics and research."
    }
}
career_paths = {
    "Data Analyst": ["sql", "excel", "power_bi", "tableau"],
    "Business Analyst": ["excel", "sql", "powerpoint"],
    "Data Scientist": ["python", "sql", "statistics", "r"],
    "BI Analyst": ["sql", "power_bi", "excel"],
    "Reporting Analyst": ["excel", "sql", "powerpoint"]
}
print("\nEnter your skills (comma separated)")
print("\nPaste Resume or Job Description\n")

text=input().lower()

user_skills=[]

for skill in top_skills.index:
    if skill in text:
        user_skills.append(skill)
user_skills = [s.strip() for s in user_input.split(",")]

matched = []
missing = []

for skill in top_skills.index[:20]:
    if skill in user_skills:
        matched.append(skill)
    else:
        missing.append(skill)

score = round((len(matched) / 20) * 100)

print("\n" + "=" * 60)
print(f"JOB MATCH SCORE : {score}%")
print("=" * 60)
print("\nMatched Skills")
for s in matched:
    print("✅", s)

print("\nMissing Skills & Recommendations")

for s in missing:
    print(f"\n❌ {s}")

    if s in skill_info:
        print("   Importance :", skill_info[s]["importance"])
        print("   Difficulty :", skill_info[s]["difficulty"])
        print("   Duration   :", skill_info[s]["time"])
        print("   Why Learn? :", skill_info[s]["description"])

# --------------------------
# Level
# --------------------------

if score <= 30:
    level = "🌱 Beginner"
elif score <= 50:
    level = "🌿 Learner"
elif score <= 70:
    level = "🚀 Intermediate"
elif score <= 90:
    level = "⭐ Job Ready"
else:
    level = "🏆 Interview Ready"

print("\n" + "="*60)
print("CURRENT LEVEL :", level)
print("="*60)

# --------------------------
# Motivation
# --------------------------

# print("\n💡 Motivation")

if score <= 30:
    print("Everyone starts somewhere.")
    print("Focus on SQL and Excel first.")
    print("Small daily progress leads to big career growth. 🚀")

elif score <= 50:
    print("Great start!")
    print("You're building a strong foundation.")
    print("Keep learning consistently.")

elif score <= 70:
    print("You're getting closer to being job ready.")
    print("A few more skills can make a big difference.")

else:
    print("Excellent!")
    print("Keep building projects and preparing for interviews.")

print("\n📚 Recommended Learning Order")
print("1. SQL")
print("2. Excel")
print("3. Power BI")
print("4. Tableau")
print("5. Statistics")

expected = min(score + 35, 100)

print(f"\n🎯 Estimated Score After Completing Roadmap : {expected}%")
print("\n" + "=" * 60)
print("🎯 Suggested Career Paths")
print("=" * 60)

for role, req_skills in career_paths.items():

    matched_count = len([s for s in req_skills if s in user_skills])

    percentage = round((matched_count / len(req_skills)) * 100)

    if percentage >= 75:
        status = "🟢 Strong Match"

    elif percentage >= 50:
        status = "🟡 Good Match"

    else:
        status = "🔴 Needs More Skills"

    print(f"\n{role}")
    print(f"Match : {percentage}%")
    print(status)