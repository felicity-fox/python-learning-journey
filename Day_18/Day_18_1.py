number_of_students=int(input("Enter students number:"))
while number_of_students<=0:
    number_of_students=int(input("Enter students number again:"))
total_of_grades=0
count_of_passed=0
count_of_failed=0
def grade_management(grade):
        if 18<=grade<=20:
            print("Excellent")
            return grade
        elif 15<=grade<18:
            print("Good")
            return grade
        elif 10<=grade<15:
            print("Pass")
            return grade
        else:
            print("Fail")
            return grade   
for number in range (number_of_students):  
    name=(input("Enter student name:"))
    grade=float(input(f"Enter {name}'s grade:"))
    while grade<0 or grade>20:
        grade=float(input("Invalid grade.Enter again:"))
    total_of_grades+=grade
    grade_management(grade)
    if 10<=grade<=20:
        count_of_passed+=1    
    else:
        count_of_failed+=1  
average=(total_of_grades/number_of_students)      
print(f"Average is {average}")
print(f"Count of passed is: {count_of_passed}")  
print(f"Count of failed is: {count_of_failed}")