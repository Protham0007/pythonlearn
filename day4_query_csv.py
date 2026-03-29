import csv

city_to_search = input("Enter city name: ").strip()

with open("data.csv", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

matched = [row for row in rows if row["city"].lower() == city_to_search.lower()]

if not matched:
    print("No records found.")
else:
    print(f"People from {city_to_search}:")
    for row in matched:
        print(f"- {row['name']} ({row['age']} years. old)   ")