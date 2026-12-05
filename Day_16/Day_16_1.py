a=int(input("Enter num1:"))
b=int(input("Enter num2:"))
c=int(input("Enter num3:"))
def calculate_average(a,b,c):
    return (a+b+c)/3
average=calculate_average(a,b,c)
if average>15:
    print("High Average")
else:
    print("Low Average")