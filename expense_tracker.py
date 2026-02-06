
### 📄 Code (copy everything)

expenses = []

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc): ")
    description = input("Enter description: ")
    expenses.append({"amount": amount, "category": category, "description": description})
    print("Expense added successfully.\n")

def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['category']} - ₹{expense['amount']} ({expense['description']})")
    print()

def total_expense():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total Expense: ₹{total}\n")

def category_summary():
    summary = {}
    for expense in expenses:
        summary[expense["category"]] = summary.get(expense["category"], 0) + expense["amount"]

    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")
    print()

while True:
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Exiting Expense Tracker.")
        break
    else:
        print("Invalid choice. Try again.\n")
