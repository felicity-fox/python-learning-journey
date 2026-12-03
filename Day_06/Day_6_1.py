num=int(input("Enter a num:"))
total=0
count=0
for i in range(1,num+1):
    if i%2==0:
        total+=i
        count+=1
print("sum: ",total)
print("count: ",count)