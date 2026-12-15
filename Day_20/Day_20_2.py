number_of_students=int(input("Enter number of students:"))
count_passed=0
count_failed=0
total_grade=0
while number_of_students<=0:
    number_of_students=int(input("Enter number of students again:"))
def grade_management(grade):
    if grade>=10:
        return "Passed"
    else:
        return "Failed"
for num in range(number_of_students):
    grade=float(input("Enter grade:"))
    while grade<0 or grade>20:
        grade=float(input("Enter grade again:"))
    result=grade_management(grade)
    print(result)
    total_grade+=grade
    if result=="Passed":
        count_passed+=1
    else:
        count_failed+=1
average=(total_grade/number_of_students)
print(f"Average is:{average}\nCount passed:{count_passed}\nCount failed:{count_failed}")