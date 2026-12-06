salary=2000
bonus=int(input("Enter bonus amount:"))
def calculate_salary(bonus):
    if bonus>500:
        tax_amount=bonus*0.10
        new_bonus=bonus-tax_amount
        final_salary=salary+new_bonus
        return final_salary
    else:
        final_salary=salary+bonus
        return final_salary
salary=calculate_salary(bonus)
print("Final salary is:",salary)