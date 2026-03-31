import json
from datetime import datetime
from collections import defaultdict

FILE = "expenses.json"

class ExpenseTracker:
    def __init__(self):
        self.expenses = self.load_data()

    def load_data(self):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []

    def save_data(self):
        with open(FILE, "w") as f:
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, amount, category):
        expense = {
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.expenses.append(expense)
        self.save_data()
        print("✅ Expense added!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded.")
            return

        for i, e in enumerate(self.expenses):
            print(f"{i+1}. ₹{e['amount']} | {e['category']} | {e['date']}")

    def total_spent(self):
        total = sum(e["amount"] for e in self.expenses)
        print(f"💸 Total spent: ₹{total}")

    def category_summary(self):
        summary = defaultdict(float)
        for e in self.expenses:
            summary[e["category"]] += e["amount"]

        print("\n📊 Category-wise spending:")
        for cat, amt in summary.items():
            print(f"{cat}: ₹{amt}")

    def search_category(self, category):
        results = [e for e in self.expenses if e["category"].lower() == category.lower()]

        if not results:
            print("No expenses found for this category.")
            return

        print(f"\nResults for '{category}':")
        for e in results:
            print(f"₹{e['amount']} | {e['date']}")

    def delete_expense(self, index):
        if 0 <= index < len(self.expenses):
            removed = self.expenses.pop(index)
            self.save_data()
            print(f"🗑️ Deleted: ₹{removed['amount']} ({removed['category']})")
        else:
            print("Invalid index.")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n==== EXPENSE TRACKER ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spent")
        print("4. Category Summary")
        print("5. Delete Expense")
        print("6. Search by Category")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            tracker.add_expense(amount, category)

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.total_spent()

        elif choice == "4":
            tracker.category_summary()

        elif choice == "5":
            index = int(input("Enter index: ")) - 1
            tracker.delete_expense(index)

        elif choice == "6":
            cat = input("Enter category: ")
            tracker.search_category(cat)

        elif choice == "7":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
