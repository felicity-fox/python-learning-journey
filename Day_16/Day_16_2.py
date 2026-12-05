a=int(input("Enter grade1:"))
b=int(input("Enter grade2:"))
c=int(input("Enter grade3:"))
def calculate_grade(a,b,c):
    return (a+b+c)/3
average_grade=calculate_grade(a,b,c)
if average_grade>17:
    print("Excellent")
elif 12<=average_grade<=17:
    print("Good")
else:
    print("Needs Improvement")