import csv

# read CSV
with open("data.csv", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

# filter people age >= 25
filtered = [row for row in rows if int(row["age"]) >= 25]

# write new CSV
with open("filtered_data.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age", "city"])
    writer.writeheader()
    writer.writerows(filtered)

print("Filtered CSV created.")
