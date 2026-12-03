num=int(input("Enter a num:"))
even_total=0
even_count=0
for i in range(1,num+1):
    if i%2==0 and i>=5:
        even_total+=i
        even_count+=1
print("sum:",even_total,"count:",even_count)