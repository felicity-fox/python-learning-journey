num=int(input("Enter a num:"))
even_total=0
odd_total=0
for i in range(1,num+1):
    if i%2==0:
        even_total+=i
    elif i%2 !=0:
        odd_total+=i
print("Even_sum:",even_total,"and","Odd_sum:",odd_total)



