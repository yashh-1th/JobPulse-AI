JOBPULSE AI - Complete Project Guide

Congratulations! 🎉
This guide contains setup, commands, project flow, pandas methods, git commands and interview notes.

1. Every Time You Open the Project

cd C:\Users\22ne1\JobPulse
.\.venv\Scripts\Activate.ps1
python main.py

2. Direct Commands

python -m src.main
python -m src.analysis.eda
python -m src.analysis.skills_analysis
python -m src.analysis.company_analysis
python -m src.analysis.salary_analysis
python -m src.analysis.market_analysis
python -m src.ai.resume_parser
python -m src.ai.job_match
python -m src.visualization
python -m src.report

3. Why use -m?

It runs a module inside the package, keeps imports working correctly, and is the professional way to execute package-based Python projects.

4. Common Errors

• ModuleNotFoundError: pandas → Activate .venv

• No module named src → Run using python -m ...

• SyntaxError → Check quotes/f-strings

5. Pandas Methods Used

• read_csv() - Load dataset

• shape() - Rows & columns

• head() - Preview

• dropna() - Remove nulls

• astype() - Convert datatype

• str.split() - Split strings

• explode() - Split list into rows

• value_counts() - Frequency

• groupby() - Grouping

• sort_values() - Sorting

• to_csv() - Save CSV

6. Project Workflow

Dataset → Cleaning → EDA → Skills Analysis → Company Analysis → Salary Analysis → Market Analysis → AI Job Match → Charts → Report

7. Git Commands

git status
git add .
git commit -m "message"
git push
git pull
git clone <repo>

8. Resume Description

Built JobPulse AI using Python, Pandas, NumPy, Matplotlib and Git. Analyzed 62K+ jobs, performed EDA, skills, salary and market analysis, developed AI Job Match Score, generated reports and charts.

9. Interview Flow

Explain: Dataset → Cleaning → EDA → Analysis → AI Job Match → Reports → GitHub.

10. Final Status

✅ Project Completed Successfully (100%)

