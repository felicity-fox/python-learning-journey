def analyze_temperature(a,b,c):
    average=(a+b+c)/3
    list_of_temperature=[a,b,c]
    highest=max(list_of_temperature)
    lowest=min(list_of_temperature)
    if average>30:
        status="Hot"
    elif 15<=average<=30:
        status="Moderate"
    else:
        status="Cold"
    return average,highest,lowest,status
average,highest,lowest,status=analyze_temperature(12,25,35)
print(f"Average:{average}\nHighest:{highest}\nLowest:{lowest}\nStatus:{status}")