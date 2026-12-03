a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
def calculate_average(a,b,c):
    sum=a+b+c
    average=sum/3
    print(f"Average is:{average}")
calculate_average(a,b,c)