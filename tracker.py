import json
from datetime import datetime

transactions = []


def save_data():
    with open("data.json", "w") as f:
        json.dump(transactions, f)
    print("Data saved.")


def load_data():
    global transactions
    try:
        with open("data.json", "r") as f:
            transactions = json.load(f)
    except FileNotFoundError:
        transactions = []


def add_transaction():
    print("\n-- Add Transaction --")
    t_type = input("Type (income/expense): ").strip().lower()

    if t_type not in ("income", "expense"):
        print("Invalid type. Please enter 'income' or 'expense'.")
        return

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("That's not a valid number.")
        return

    description = input("Description: ").strip()

    transactions.append({
        "type": t_type,
        "amount": amount,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    print("Transaction saved!")


def show_transactions():
    if not transactions:
        print("\nNo transactions yet.")
        return

    print("\n-- All Transactions --")
    for i, t in enumerate(transactions, start=1):
        sign = "+" if t["type"] == "income" else "-"
        print(f"{i}. [{t['type'].upper()}] {sign}{t['amount']:.2f} — {t['description']} ({t.get('date', 'no date')})")


def show_balance():
    total = 0
    for t in transactions:
        if t["type"] == "income":
            total += t["amount"]
        else:
            total -= t["amount"]

    print(f"\nCurrent Balance: {total:.2f}")


def delete_transaction():
    if not transactions:
        print("\nNo transactions to delete.")
        return

    show_transactions()

    try:
        choice = int(input("\nEnter the number of the transaction to delete: "))
    except ValueError:
        print("That's not a valid number.")
        return

    if choice < 1 or choice > len(transactions):
        print("That number is not in the list.")
        return

    removed = transactions.pop(choice - 1)
    print(f"Deleted: {removed['description']} ({removed['amount']})")


def filter_transactions():
    t_type = input("\nShow only (income/expense): ").strip().lower()

    if t_type not in ("income", "expense"):
        print("Invalid type.")
        return

    results = []
    for t in transactions:
        if t["type"] == t_type:
            results.append(t)

    if not results:
        print(f"No {t_type} transactions found.")
        return

    print(f"\n-- {t_type.upper()} Transactions --")
    for i, t in enumerate(results, start=1):
        sign = "+" if t["type"] == "income" else "-"
        print(f"{i}. {sign}{t['amount']:.2f} — {t['description']} ({t.get('date', 'no date')})")


def monthly_summary():
    if not transactions:
        print("\nNo transactions yet.")
        return

    summary = {}
    for t in transactions:
        month = t.get("date", None)
        if month is None:
            month = "unknown"
        else:
            month = month[:7]  

        if month not in summary:
            summary[month] = {"income": 0, "expense": 0}

        if t["type"] == "income":
            summary[month]["income"] += t["amount"]
        else:
            summary[month]["expense"] += t["amount"]

    print("\n-- Monthly Summary --")
    for month, data in summary.items():
        net = data["income"] - data["expense"]
        print(f"\n{month}")
        print(f"  Income:  +{data['income']:.2f}")
        print(f"  Expense: -{data['expense']:.2f}")
        print(f"  Net:      {net:.2f}")


def main():
    load_data()
    print("Welcome to your Financial Tracker!")

    while True:
        print("\nWhat do you want to do?")
        print("1. Add transaction")
        print("2. View transactions")
        print("3. Check balance")
        print("4. Delete a transaction")
        print("5. Filter by type")
        print("6. Monthly summary")
        print("7. Quit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            add_transaction()
        elif choice == "2":
            show_transactions()
        elif choice == "3":
            show_balance()
        elif choice == "4":
            delete_transaction()
        elif choice == "5":
            filter_transactions()
        elif choice == "6":
            monthly_summary()
        elif choice == "7":
            save_data()
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


main()