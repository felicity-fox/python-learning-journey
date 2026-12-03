nums=int(input("Enter the number of numbers:"))
positive_count=0
negative_count=0
zero_count=0
total_positive=0
numbers=[]
for i in range(nums):
    num=int(input("Enter a number:"))
    numbers.append(num)
for num in numbers:
    if num>0:
        positive_count+=1
        total_positive+=num
    elif num<0:
        negative_count+=1
    else:
        zero_count+=1
print(f"Positive numbers:{positive_count}")
print(f"Negative numbers:{negative_count}")
print(f"Zeros:{zero_count}")
print(f"sum of positive numbers:{total_positive}")