# import os

# while True:

#     print("\n" + "=" * 60)
#     print("                 JOBPULSE AI")
#     print("=" * 60)

#     print("1. Dataset Overview")
#     print("2. EDA")
#     print("3. Skills Analysis")
#     print("4. Company Analysis")
#     print("5. Salary Analysis")
#     print("6. Market Analysis")
#     print("7. Resume Parser")
#     print("8. Job Match Score")
#     print("9. Generate Charts")
#     print("10. Generate Report")
#     print("11. Exit")

#     choice = input("\nEnter Choice : ").strip().lower()

#     if choice == "1":
#         os.system("python src/main.py")

#     elif choice == "2" or choice == "eda":
#         os.system("python src/analysis/eda.py")

#     elif choice == "3" or choice == "skills":
#         os.system("python src/analysis/skills_analysis.py")

#     elif choice == "4" or choice == "company":
#         os.system("python src/analysis/company_analysis.py")

#     elif choice == "5" or choice == "salary":
#         os.system("python src/analysis/salary_analysis.py")

#     elif choice == "6" or choice == "market":
#         os.system("python src/analysis/market_analysis.py")

#     elif choice == "7" or choice == "resume":
#         os.system("python src/ai/resume_parser.py")

#     elif choice == "8" or choice == "match":
#         os.system("python src/ai/job_match.py")

#     elif choice=="9" or choice=="charts":
#         os.system("python src/visualization.py")

#     elif choice=="10" or choice=="report":
#         os.system("python src/report.py")

#     elif choice=="11" or choice=="exit":
#         print("\nThanks for using JobPulse AI ❤️")
#         break

#     else:
#         print("\n❌ Invalid Choice!")





import os

while True:

    print("\n" + "=" * 60)
    print("                 JOBPULSE AI")
    print("=" * 60)

    print("1. Dataset Overview")
    print("2. EDA")
    print("3. Skills Analysis")
    print("4. Company Analysis")
    print("5. Salary Analysis")
    print("6. Market Analysis")
    print("7. Resume Parser")
    print("8. Job Match Score")
    print("9. Generate Charts")
    print("10. Generate Report")
    print("11. Exit")

    choice = input("\nEnter Choice : ").strip().lower()

    if choice == "1":
        os.system("python -m src.main")

    elif choice == "2" or choice == "eda":
        os.system("python -m src.analysis.eda")

    elif choice == "3" or choice == "skills":
        os.system("python -m src.analysis.skills_analysis")

    elif choice == "4" or choice == "company":
        os.system("python -m src.analysis.company_analysis")

    elif choice == "5" or choice == "salary":
        os.system("python -m src.analysis.salary_analysis")

    elif choice == "6" or choice == "market":
        os.system("python -m src.analysis.market_analysis")

    elif choice == "7" or choice == "resume":
        os.system("python -m src.ai.resume_parser")

    elif choice == "8" or choice == "match":
        os.system("python -m src.ai.job_match")

    elif choice == "9" or choice == "charts":
        os.system("python -m src.visualization")

    elif choice == "10" or choice == "report":
        os.system("python -m src.report")

    elif choice == "11" or choice == "exit":
        print("\nThanks for using JobPulse AI ❤️")
        break

    else:
        print("\n❌ Invalid Choice!")