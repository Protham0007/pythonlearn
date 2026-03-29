import csv

with open("data.csv", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

# add a new column based on age
for row in rows:
    age = int(row["age"])
    if age >= 25:
        row["category"] = "Senior"
    else:
        row["category"] = "Junior"

with open("enriched_data.csv", "w", newline="") as file:
    fieldnames = ["name", "age", "city", "category"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Enriched CSV created.")
