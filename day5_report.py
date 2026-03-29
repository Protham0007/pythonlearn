import csv
from datetime import datetime

with open("data.csv", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

total_people = len(rows)
average_age = sum(int(row["age"]) for row in rows) / total_people

report_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report = f"""
REPORT GENERATED AT: {report_time}

Total people: {total_people}
Average age: {average_age:.1f}
"""

with open("report.txt", "w") as file:
    file.write(report)

print("Report generated successfully.")
