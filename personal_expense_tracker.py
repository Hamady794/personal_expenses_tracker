# Project Idea: Personal Expense Tracker (CLI app)
# Build a command-line tool that lets you track your daily expenses and analyze them.

all_expenses = []
users = input("User name: ")

while True:
    category = input("Expense category: ")
    if category == "q":
        break
    amount = int(input("Amount: "))
    if amount < 0:
        break
    expenses = {category: amount}
    all_expenses.append(expenses)

total = sum(expense[category] for expense in all_expenses for category in expense )
print(f"My monthly expenses are :{all_expenses}$")
print(f"Total = {total}")
