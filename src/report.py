from datetime import datetime

report = open("reports/jobpulse_report.txt", "w")

report.write("="*60+"\n")
report.write("JOBPULSE AI REPORT\n")
report.write("="*60+"\n")

report.write(f"\nGenerated On : {datetime.now()}\n")

report.write("\nProject : JobPulse AI\n")
report.write("Status : Successful\n")

report.close()

print("✅ Report Generated Successfully")