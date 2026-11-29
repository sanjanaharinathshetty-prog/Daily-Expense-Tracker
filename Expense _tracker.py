
expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    expenses.append({"name": name, "amount": amount})
    print("Expense added successfully!")

def view_expenses():
    total = 0
    print("\n--- Your Expenses ---")
    for expense in expenses:
        print(expense["name"], "-", expense["amount"])
        total += expense["amount"]
    print("Total spending:", total)

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
