import csv
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

expenses = []


def load_expenses():
    try:
        with open("expenses.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except FileNotFoundError:
        pass


def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        fieldnames = ["amount", "category", "date"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved successfully!")


def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break

        except ValueError:
            print("Invalid amount. Please enter a number.")

    while True:
        category = input("Enter category: ").strip()

        if category:
            break

        print("Category cannot be empty.")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\nDate          Category       Amount")
    print("-------------------------------------")

    for expense in expenses:
        print(
            f"{expense['date']}    "
            f"{expense['category']}       "
            f"₹{expense['amount']}"
        )


def generate_report():
    if not expenses:
        print("No expenses available for report.")
        return

    total_spending = sum(expense["amount"] for expense in expenses)

    number_of_expenses = len(expenses)

    average_expense = total_spending / number_of_expenses

    highest_expense = max(
        expenses,
        key=lambda expense: expense["amount"]
    )

    lowest_expense = min(
        expenses,
        key=lambda expense: expense["amount"]
    )

    category_spending = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_spending:
            category_spending[category] += amount
        else:
            category_spending[category] = amount

    monthly_spending = {}

    for expense in expenses:
        month = expense["date"][:7]
        amount = expense["amount"]

        if month in monthly_spending:
            monthly_spending[month] += amount
        else:
            monthly_spending[month] = amount

    print("\nExpense Report")
    print("--------------")

    print(f"Total Spending: ₹{total_spending}")
    print(f"Number of Expenses: {number_of_expenses}")
    print(f"Average Expense: ₹{average_expense}")
    print(f"Highest Expense: ₹{highest_expense['amount']}")
    print(f"Lowest Expense: ₹{lowest_expense['amount']}")

    print("\nCategory-wise Spending")
    print("----------------------")

    for category, amount in category_spending.items():
        print(f"{category}: ₹{amount}")

    print("\nMonthly Spending")
    print("----------------")

    for month, amount in monthly_spending.items():
        print(f"{month}: ₹{amount}")


def view_today_expenses():
    today = datetime.now().strftime("%Y-%m-%d")

    found = False

    print("\nToday's Expenses")
    print("----------------")

    for expense in expenses:
        if expense["date"] == today:
            print(
                f"{expense['date']}    "
                f"{expense['category']}    "
                f"₹{expense['amount']}"
            )

            found = True

    if not found:
        print("No expenses found for today.")


def view_week_expenses():
    today = datetime.now().date()

    start_of_week = today - timedelta(days=today.weekday())

    found = False

    print("\nThis Week's Expenses")
    print("--------------------")

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"],
            "%Y-%m-%d"
        ).date()

        if start_of_week <= expense_date <= today:
            print(
                f"{expense['date']}    "
                f"{expense['category']}    "
                f"₹{expense['amount']}"
            )

            found = True

    if not found:
        print("No expenses found for this week.")


def view_month_expenses():
    today = datetime.now().date()

    current_year = today.year
    current_month = today.month

    found = False

    print("\nThis Month's Expenses")
    print("---------------------")

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"],
            "%Y-%m-%d"
        ).date()

        if (
            expense_date.year == current_year
            and expense_date.month == current_month
        ):
            print(
                f"{expense['date']}    "
                f"{expense['category']}    "
                f"₹{expense['amount']}"
            )

            found = True

    if not found:
        print("No expenses found for this month.")


def create_category_bar_chart():
    if not expenses:
        print("No expenses available for chart.")
        return

    category_spending = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_spending:
            category_spending[category] += amount
        else:
            category_spending[category] = amount

    categories = list(category_spending.keys())
    amounts = list(category_spending.values())

    plt.bar(categories, amounts)

    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")

    plt.tight_layout()

    plt.savefig("charts/category_spending_bar.png")
    plt.show()

    plt.close()


def create_category_pie_chart():
    if not expenses:
        print("No expenses available for chart.")
        return

    category_spending = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_spending:
            category_spending[category] += amount
        else:
            category_spending[category] = amount

    categories = list(category_spending.keys())
    amounts = list(category_spending.values())

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%"
    )

    plt.title("Category-wise Spending")

    plt.savefig("charts/category_spending_pie.png")
    plt.show()

    plt.close()


def create_monthly_spending_chart():
    if not expenses:
        print("No expenses available for chart.")
        return

    monthly_spending = {}

    for expense in expenses:
        expense_date = datetime.strptime(
            expense["date"],
            "%Y-%m-%d"
        ).date()

        month = expense_date.strftime("%Y-%m")

        if month in monthly_spending:
            monthly_spending[month] += expense["amount"]
        else:
            monthly_spending[month] = expense["amount"]

    months = list(monthly_spending.keys())
    amounts = list(monthly_spending.values())

    plt.bar(months, amounts)

    plt.title("Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")

    plt.tight_layout()

    plt.savefig("charts/monthly_spending.png")
    plt.show()

    plt.close()