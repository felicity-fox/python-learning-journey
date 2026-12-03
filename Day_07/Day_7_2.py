num=int(input("Enter a num:"))
odd_numbers=[]
total=0
count=0
for i in range(1,num+1):
    if i%2 !=0:
        odd_numbers.append(i)
        total+=i
        count+=1
print(f"odd_numbers={odd_numbers}\nsum:{total}\nCount:{count}")