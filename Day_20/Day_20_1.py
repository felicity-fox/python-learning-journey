numbers=[]
odd=[]
even=[]
total=0
count=0
for i in range(5):
    num=int(input("Enter a num:"))
    numbers.append(num)
for num in numbers:
    total+=num
    count+=1
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
average=(total/count)
print(f"Average is:{average}\nOdd:{len(odd)}\nEven:{len(even)}")