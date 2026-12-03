num=int(input("Enter a num:"))
even_numbers=[]
odd_numbers=[]
even_total=0
odd_total=0
even_count=0
odd_count=0
for i in range(1,num+1):
    if i%2==0:
        even_numbers.append(i)
        even_total+=i
        even_count+=1
    elif i%2 !=0:
        odd_numbers.append(i)
        odd_total+=i
        odd_count+=1
print(f"Even numbers:{even_numbers}\nOdd numbers:{odd_numbers}\nEven sum:{even_total}\nOddsum:{odd_total}\nEven count:{even_count}\nOdd count:{odd_count}")