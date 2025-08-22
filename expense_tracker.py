import json
import os
from datetime import date, datetime
from collections import defaultdict

FILE = "expenses.json"


def load_data():
    if not os.path.exists(FILE):
        print("Debug: No data file found.")
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            print(f"Debug: Data loaded from {FILE} -> {data}")
            return data
    except Exception as e:
        print(f"Debug: Error loading data: {e}")
        return []

def save_data(data):
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"Debug: Data saved to {FILE} -> {data}")
    except Exception as e:
        print(f"Debug: Error saving data: {e}")

def parse_date(d):
    try:
        return datetime.strptime(d, "%Y-%m-%d").date()
    except Exception:
        return None

def add_expense(data):
    print("\nAdd Expense")
    print("-" * 30)
    while True:
        raw = input("Amount (e.g., 199.50): ").strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    category = input("Category (food/transport/etc.): ").strip() or "Misc"
    raw_date = input("Date [YYYY-MM-DD] (Enter for today): ").strip()
    the_date = raw_date if raw_date else str(date.today())

    new_id = (data[-1]["id"] + 1) if data else 1
    new_expense = {"id": new_id, "amount": amount, "category": category, "date": the_date}
    data.append(new_expense)
    print(f"Debug: Adding expense -> {new_expense}")
    save_data(data)
    print("Saved!\n")

def list_recent(data, n=5):
    print("\nRecent Expenses")
    print("-" * 30)
    if not data:
        print("(none yet)")
        return
    for e in sorted(data, key=lambda x: x["date"], reverse=True)[:n]:
        print(f"#{e['id']:>3}  {e['date']}  {e['category']:<12} ₹{e['amount']:.2f}")

def total_spending(data):
    total = sum(e["amount"] for e in data)
    print("\nTotal Spending")
    print("-" * 30)
    print(f"₹{total:.2f}")

def by_category(data):
    print("\nSpending by Category")
    print("-" * 30)
    if not data:
        print("(no expenses recorded)")
        return
    totals = defaultdict(float)
    for e in data:
        totals[e["category"]] += e["amount"]
    for cat, amt in totals.items():
        print(f"{cat:<12} ₹{amt:.2f}")

def by_time(data):
    print("\nSpending Over Time")
    print("-" * 30)
    print("Debug:",data)
    if not data:
        print("(no expenses recorded)")
        return

    daily, weekly, monthly = defaultdict(float), defaultdict(float), defaultdict(float)

    for e in data:
        d = parse_date(e["date"])
        if not d:
            continue
        daily[d] += e["amount"]
        week = d.strftime("%Y-W%U")
        weekly[week] += e["amount"]
        month = d.strftime("%Y-%m")
        monthly[month] += e["amount"]

    print("Daily Totals:")
    for d, amt in sorted(daily.items()):
        print(f"{d}  ₹{amt:.2f}")

    print("\nWeekly Totals:")
    for w, amt in sorted(weekly.items()):
        print(f"{w}  ₹{amt:.2f}")

    print("\nMonthly Totals:")
    for m, amt in sorted(monthly.items()):
        print(f"{m}  ₹{amt:.2f}")

def edit_expense(data):
    try:
        expense_id = int(input("Enter ID of expense to edit: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    for e in data:
        if e["id"] == expense_id:
            print(f"Editing {e}")
            new_amount = input(f"New amount (Enter to keep {e['amount']}): ").strip()
            if new_amount:
                try:
                    e["amount"] = float(new_amount)
                except ValueError:
                    print("Invalid number, keeping old amount.")
            new_cat = input(f"New category (Enter to keep {e['category']}): ").strip()
            if new_cat:
                e["category"] = new_cat
            new_date = input(f"New date [YYYY-MM-DD] (Enter to keep {e['date']}): ").strip()
            if new_date:
                e["date"] = new_date
            print(f"Debug: Updated expense -> {e}")
            save_data(data)
            print("Updated!\n")
            return
    print("Expense not found.")

def delete_expense(data):
    try:
        expense_id = int(input("Enter ID of expense to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    for i, e in enumerate(data):
        if e["id"] == expense_id:
            print(f"Deleting {e}")
            confirm = input("Are you sure? (y/n): ").strip().lower()
            if confirm == "y":
                data.pop(i)
                print(f"Debug: Deleted expense with id {expense_id}")
                save_data(data)
                print("Deleted!\n")
            return
    print("Expense not found.")

def menu():
    print("\n===== Expense Tracker =====")
    print("1) Add expense")
    print("2) Show recent expenses")
    print("3) Show total spending")
    print("4) Show spending by category")
    print("5) Show spending over time")
    print("6) Edit an expense")
    print("7) Delete an expense")
    print("8) Exit")

def main():
    data = load_data()
    while True:
        menu()
        choice = input("Choose 1-8: ").strip()
        if choice == "1":
            add_expense(data)
        elif choice == "2":
            list_recent(data)
        elif choice == "3":
            total_spending(data)
        elif choice == "4":
            by_category(data)
        elif choice == "5":
            by_time(data)
        elif choice == "6":
            edit_expense(data)
        elif choice == "7":
            delete_expense(data)
        elif choice == "8":
            save_data(data)
            print("Goodbye! Data saved.")
            break
        else:
            print("Please choose a valid option (1-8).")

if __name__ == "__main__":
    main()
