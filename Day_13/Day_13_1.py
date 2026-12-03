positive=[]
negative=[]
zeros_count=0
positive_total=0
numbers=[15,-4,8,22,-9,0,13,6,-2]
for num in numbers:
    if num>0:
        positive.append(num)
        positive_total+=num
    if num<0:
        negative.append(num)
    if num==0:
        zeros_count+=1
print(f"Positive:{positive}\nNegative:{negative}\nPositive_total:{positive_total}\nZeros_count:{zeros_count}")

