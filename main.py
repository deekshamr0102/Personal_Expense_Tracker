from expense_manager import (
    load_expenses,
    save_expenses,
    add_expense,
    view_expenses,
    generate_report,
    view_today_expenses,
    view_week_expenses,
    view_month_expenses,
    create_category_bar_chart,
    create_category_pie_chart,
    create_monthly_spending_chart
)


def main():

    load_expenses()

    while True:

        print("\nWelcome to Personal Expense Tracker!")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. Generate Report")
        print("4. Today's Expenses")
        print("5. This Week's Expenses")
        print("6. This Month's Expenses")
        print("7. Generate Charts")
        print("8. Save and Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            generate_report()

        elif choice == "4":
            view_today_expenses()

        elif choice == "5":
            view_week_expenses()

        elif choice == "6":
            view_month_expenses()

        elif choice == "7":
            create_category_bar_chart()
            create_category_pie_chart()
            create_monthly_spending_chart()

        elif choice == "8":
            save_expenses()
            print("Exiting program. Goodbye!")
            break

        else:
            print(
                "Invalid choice. "
                "Please enter a number between 1 and 8."
            )


if __name__ == "__main__":
    main()