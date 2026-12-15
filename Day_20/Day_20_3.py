import random
x=random.randint(1,100)
count_try=0
num=int(input("Enter your guess:"))
while num<1 or num>100:
    num=int(input("Enter a number between 1 and 100:"))
while num!=x:
    count_try+=1
    if num<x:
        print("Too low")
    elif num>x:
        print("Too high")
    num=int(input("Enter your guess again:"))    
count_try+=1
print("Correct")
print(f"Count try is:{count_try}")