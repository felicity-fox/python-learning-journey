positive=[]
negative=[]
count=0
numbers=[12,-5,8,0,-21,4,17,-3,10]
for i in numbers:
    if i>0:
        positive.append(i)
    if i<0:
        negative.append(i)
    if i==0:
        count+=1
print(f"Positive:{positive}\nNegative:{negative}\nZeros:{count}")