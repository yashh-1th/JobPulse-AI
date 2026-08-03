import os
import sys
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
        os.system(f'"{sys.executable}" -m src.main')

    elif choice == "2" or choice == "eda":
        os.system(f'"{sys.executable}" -m src.analysis.eda')

    elif choice == "3" or choice == "skills":
        os.system(f'"{sys.executable}" -m src.analysis.skills_analysis')

    elif choice == "4" or choice == "company":
        os.system(f'"{sys.executable}" -m src.analysis.company_analysis')

    elif choice == "5" or choice == "salary":
        os.system(f'"{sys.executable}" -m src.analysis.salary_analysis')

    elif choice == "6" or choice == "market":
        os.system(f'"{sys.executable}" -m src.analysis.market_analysis')

    elif choice == "7" or choice == "resume":
        os.system(f'"{sys.executable}" -m src.ai.resume_parser')

    elif choice == "8" or choice == "match":
        os.system(f'"{sys.executable}" -m src.ai.job_match')

    elif choice == "9" or choice == "charts":
        os.system(f'"{sys.executable}" -m src.visualization')

    elif choice == "10" or choice == "report":
        os.system(f'"{sys.executable}" -m src.report')

    elif choice == "11" or choice == "exit":
        print("\nThanks for using JobPulse AI ❤️")
        break

    else:
        print("\n❌ Invalid Choice!")