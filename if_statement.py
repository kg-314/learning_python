def is_balance_low(balance: int) -> None:
    if balance <= 100:
        print("Warning: Low balance.")

# Unlike functions, AND UNLIKE JAVA, a variable defined inside of an if statement does not 
# have a different scope than where the if statement was defined.
# Python if statements DO NOT create their own scope.
# More detailed note: It is actually the {} curly braces that are directly creating a new
# scope in Java, according to the internet.
# If statements in python stay in the scope of the function they were defined.

def pay_bill(balance: int, bill: int) -> int:
    new_balance = balance
    if balance >= bill:
        new_balance = balance = bill
        return new_balance
    return balance

is_balance_low(99)
is_balance_low(100)
is_balance_low(101)

print(pay_bill(100, 50))
print(pay_bill(50, 55))
print(pay_bill(20, 15))