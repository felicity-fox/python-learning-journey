def analyze_number(number):
    square=number**2
    cube=number**3
    if number%2==0:
        status="Even"
    else:
        status="Odd"
    return square,cube,status
square,cube,status=analyze_number(4)
print(f"{square}\n{cube}\n{status}")