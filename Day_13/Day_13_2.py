number=[15,-4,8,22,-9,0,13,6,-2]
largest=number[0]
smallest=number[0]
positive_count=0
positive_total=0
for num in number:
    if num>largest:
        largest=num
    if num<smallest:
        smallest=num
    if num>0:
        positive_count+=1
        positive_total+=num
print(f"Largest:{largest}\nSmallest:{smallest}\nAerage:{positive_total/positive_count}")