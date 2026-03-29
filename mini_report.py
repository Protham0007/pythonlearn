people=[
    {"name": "Aman", "age": 23},
    {"name": "Riya", "age": 27},
    {"name": "Kunal", "age": 19},
    {"name": "Sneha", "age": 32}
]

adults=[]
young=[]
for person in people:
    if(person["age"]>25):
        adults.append(person["name"])
    else:
        young.append(person["name"])
        
x= len(adults)
y= len(young)
print("Adults:", x)
print("Youth:", y)

with open("age_report.txt", "w") as f:
    f.write("Adults: " + str(x) + "\n")
    f.write("Young: " + str(y) + "\n")

