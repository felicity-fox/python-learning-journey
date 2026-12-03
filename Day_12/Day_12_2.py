Even=[]
Odd=[]
numbers=[12,5,8,21,4,17,10,3]
for i in numbers:
    if i%2==0:
        Even.append(i)
    if i%2!=0:
        Odd.append(i)
print(f"Even:{Even}\nOdd:{Odd}")