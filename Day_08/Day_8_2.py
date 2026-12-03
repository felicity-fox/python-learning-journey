grades_of_students=int(input("Enter the numbers of grades:"))
grades=[]
count_passed=0
count_failed=0
count_exellent=0
total_passed=0
for i in range(grades_of_students):
    grade=int(input("Enter a grade:"))
    grades.append(grade)
for grade in grades:
    if grade>=10:
        count_passed+=1
        total_passed+=grade
    if grade>=18:
        count_exellent+=1
    if grade<10:
        count_failed+=1
print(f"Passed:{count_passed}\nFailed:{count_failed}\nExellent:{count_exellent}\nSum of passed grades:{total_passed}")