def calculate_status(a,b,c):
    total=a+b+c
    average=(a+b+c)/3
    l=[a,b,c]
    largest=max(l)
    return total,average,largest
total,average,largest=calculate_status(12,18,30)
print(f"{total}\n{average}\n{largest}")