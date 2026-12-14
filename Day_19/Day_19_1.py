count=0
import random
x=random.randint(1,100)
num=int(input("Enter a num:"))
count+=1
while x!=num:
    count+=1
    if num<x:
        print("Too low")
    elif num>x:
        print("Too high")
    num=int(input("Enter a num:"))
if num==x:
    print("Hooray")    
print(f"Count try is: {count}")