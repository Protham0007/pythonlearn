marks= []
count = int(input("How many subjects? "))

for i in range(count):
    mark = int(input("Enter mark: "))
    marks.append(mark)
    
print("Marks entered: ", marks)

if len(marks)==0:
    print("No Input Found") 
else:
    total=sum(marks) 
    avg=total/len(marks)
    if avg>=90:
        grade="A"
    elif avg>=75:
        grade="B"
    elif avg>=50:
        grade="C"
    else:
        grade="Fail" 
        
        
    print("The sum is: ", total)
    print(" The average is: ", avg)
    print("Grade: ", grade)

    with open("grade_report.txt", "w") as f:
        f.write(f"Marks:  {marks}\n")
        f.write(f"Total:  {total}\n")
        f.write(f"Average:  {avg}\n")
        f.write(f"Grade: {grade}")