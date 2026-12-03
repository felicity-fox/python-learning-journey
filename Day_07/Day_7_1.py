num=int(input("Enter a num:"))
total=0
count=0
numbers=[]
for i in range(1,num+1):
    if i%2==0 and i>5:
        numbers.append(i)
        total+=i
        count+=1
print("Numbers:",numbers)
print("sum:",total)
print("count:",count)