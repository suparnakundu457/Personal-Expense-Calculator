def personal_expense_calculator():
    print("=== PERSONAL EXPENSE CALCULATOR ===")

    while True:
        try:
            monthly_budget=float(input("Enter your monthly budget amount: "))
            if monthly_budget<0:
                print("Budget cannot be negative! Please try again!")
                continue
            break
        except ValueError:
            print("Invalid Input! Please enter a numeric value!")

    expenses=[]

    while True:
        print("\n --- Add an Expense ---")
        try:
            amount=float(input("Enter expense amount: "))
            if amount<=0:
                print("Expense amount must be greater than zero!")
                continue
        except ValueError:
            print("Invalid amount! Please enter a number!")
            continue

        category=input("Enter category: ").strip().title()
        description=input("Enter a short description: ").strip()

        expenses.append({
            "amount":amount,
            "category":category,
            "description":description
        })

        choice=input("Do you want to add another expense? (y/n): ").strip().lower()
        if choice!='y':
            break

    if not expenses:
        print("\n No expenses are recorded during this session!")
        return

    total_expenditure=sum(item["amount"] for item in expenses)
    if total_expenditure<=monthly_budget:
        remaining_budget=monthly_budget-total_expenditure
    else:
        remaining_budget=0
    
    category_totals={}
    for item in expenses:
        cat=item["category"]
        category_totals[cat]=category_totals.get(cat,0)+item["amount"]

    highest_expense=max(expenses,key=lambda x: x["amount"])
    average_expense=total_expenditure/len(expenses)

    print("\n" + "=" * 45)
    print("--- EXPENSE SUMMARY REPORT ---")
    print("=" * 45)

    print("\n 1. List of entered expenses: ")
    for idx,item in enumerate(expenses,start=1):
        print(f" {idx}.[{item['category']}] {item['description']} - {item['amount']:.2f}")

    print("\n 2. Category-Wise Totals: ")
    for cat,total in category_totals.items():
        print(f" -{cat}:{total:.2f}")

    print("\n 3. Expense Statistics: ")
    print(f" -Highest Expense: {highest_expense['amount']:.2f} ({highest_expense['description']} - {highest_expense['category']})")
    print(f" -Average Expense: {average_expense:.2f}")

    print("\n 4. Budget Overview: ")
    print(f" -Monthly Budget: {monthly_budget:.2f}")
    print(f" -Total Expenditure: {total_expenditure:.2f}")
    print(f" -Remaining Budget: {remaining_budget:.2f}")

    if total_expenditure>monthly_budget:
        overspent=total_expenditure-monthly_budget
        print(f" \n WARNING! BUDGET EXCEEDED BY {overspent:.2f}!")
    else:
        print("\n BUDGET STATUS: YOU ARE WITHIN YOUR MONTHLY BUDGET.")
    print("=" * 45)

if __name__=="__main__":
    personal_expense_calculator()