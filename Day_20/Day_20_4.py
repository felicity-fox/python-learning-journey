numbers=[]
total=0
negative_count=0
positive_count=0
num=int(input("Enter a num(0 to stop):"))
while num!=0:
    numbers.append(num)
    total+=num
    num=int(input("Enter a num(0 to stop):"))
def largest(numbers):
   largest=numbers[0]
   for num in numbers:
       if num>largest:
           largest=num
   return largest
def smallest(numbers):
    smallest=numbers[0]
    for num in numbers:
        if num<smallest:
            smallest=num
    return smallest
for num in numbers:
    if num<0:
        negative_count+=1
    elif num>0:
        positive_count+=1
if len(numbers)>0:
    average=(total/len(numbers))
    l=largest(numbers)
    s=smallest(numbers)
    print(f"Largest:{l}\nSmallest:{s}Average:{average}\nPositive count:{positive_count}\nnegative count:{negative_count}")
else:
    print("No numbers entered")