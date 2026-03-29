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

marks=[]

sub_n=int(input("Mention the number of subjects: "))

for i in range(sub_n):
   mark= int(input("Enter the Mark: "))
   marks.append(mark)

n=len(marks)

if n==0:
    print("The number of subjects entered is below 1")
else:
    total=0
    for i in range(n):
        total=total+marks[i]
    
    avg=total/n
    if avg>=90:
        grade="A"
    elif 75<=avg<90:
        grade= "B"
    elif 50<=avg<75:
        grade= "C"
    else:
        grade= "Fail"
           
    with open("grade_calc_recap_report.txt", "w") as f:
        f.write(f"The marks are: {marks}\n")
        f.write(f"The Total is: {total}\n")
        f.write(f"The average is: {avg}\n")
        f.write(f"The grade is: {grade}")
        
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
