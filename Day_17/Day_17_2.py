wallet=500
purchase_amount=int(input("Enter purchase amount:"))
def purchase(purchase_amount):
    if purchase_amount>wallet:
        print("Balance is:",wallet)
        print("Insufficient balance.")
        return wallet
    else:
        print("Purchase successful.")
        new_amount=wallet-purchase_amount
        return new_amount
wallet=purchase(purchase_amount)
print("New balance is:",wallet)