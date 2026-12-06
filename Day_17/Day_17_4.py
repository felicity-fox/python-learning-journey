balance=1000
transaction_amount=int(input("Enter transaction amount:"))
if transaction_amount>0:
    transaction_type=str(input("Enter transaction type(deposit/withdraw)?"))

    def bank_transaction(transaction_amount,transaction_type):

        if transaction_type=="deposit":
            new_balance=transaction_amount+balance
            return new_balance
    
        elif transaction_type=="withdraw":
            if transaction_amount<=balance:
                new_balance=balance-transaction_amount
                return new_balance
            else:
                print("Insufficient balance")
                return balance
        
    if (transaction_type=="deposit" or transaction_type=="withdraw"):
        final_balance=bank_transaction(transaction_amount,transaction_type)
        print("Your balance is:",final_balance)
    else:
        print("Invalid transaction")
else:
    print("Please enter a positive amount.")