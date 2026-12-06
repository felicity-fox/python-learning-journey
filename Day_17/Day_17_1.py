balance=100
amount=int(input("Enter amount:"))
def deposit(amount):
    new_balance=balance+amount
    print("New balance is:",new_balance)
deposit(amount)