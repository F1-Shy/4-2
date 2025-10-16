# Assignment 4-2: Nested if Statements in Python.

# Input Section
employee_name = input("Enter Employee Name: ")
num_shifts = int(input("Enter number of shfifts: "))
num_transactions = int(input("Enter number of transactions: "))
total_value = float(input("Enter transactions dollar value: "))

# Calculations for productivity score.
average_transaction_value = total_value / num_transactions
productivity_score = average_transaction_value / num_shifts

# Determining the bonuses of employees using nested if statements.
if productivity_score <= 30:
    bonus = 50.0
else:
    if productivity_score <= 69:
        bonus = 75.0
    else:
        if productivity_score <= 199:
            bonus = 100.0
        else:
            bonus =200.0

# The Results of the employees' Bonus! (Output)
print(f"Employee Name: {employee_name}")
print(f"Employee Bonus: ${bonus}")