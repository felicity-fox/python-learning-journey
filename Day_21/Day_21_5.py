def calculate_price(price,percent=10):
    percent=price*percent/100
    total_price=price-percent
    return total_price
print(calculate_price(200))
print(calculate_price(200,20))