
import math
from datetime import date
from database import save_expense, get_all_expenses, save_budget, get_budget

Type_of_purchases = tuple[str, float, str, str]

CATEGORIES = ['food', 'shopping', 'transport', 'entertainment', 'other']


def first_menu() -> None:
    '''This function prints the first menu for the expense tracker.
    '''
    print('-------This is an Expense Tracker app-------')
    print('This expense tracker lets you add expenses and a budget and you can')
    print('see all the expenses and the remaining budget for the month.')
    menu()


def menu() -> None:
    '''This function prints the menu for the expense tracker.
    '''
    print('1. Add expense')
    print('2. Add initial budget')
    print('3. View expenses')
    print('4. View total expenses')
    print('5. View initial budget')
    print('6. View remaining budget')
    print('7. Exit')


def get_choice() -> int:
    '''This function asks for a valid menu choice (1-7).
    '''
    choice_prompt = 'Choose an option (1-7): '
    while True:
        try:
            choice = int(input(choice_prompt))
            if choice in [1, 2, 3, 4, 5, 6, 7]:
                return choice
            else:
                print('Invalid option. Choose a number between 1 and 7.')
        except ValueError:
            print('Invalid input. Please enter a number.')


def verif_purchase() -> str:
    '''This function verifies the validity of the purchase.
    '''
    purchase_prompt = 'Add your purchase: '
    while True:
        purchase = input(purchase_prompt)
        if purchase.strip() != '':
            return purchase.strip()
        else:
            print('Invalid purchase.')


def verif_price() -> float:
    '''This function verifies the validity of the price.
    '''
    price_prompt = 'Add the price for that purchase: '
    while True:
        try:
            price = float(input(price_prompt))
            if price > 0 and math.isfinite(price):
                return price
            else:
                print('Invalid price. Enter a positive number.')
        except ValueError:
            print('Invalid input. Please enter a number.')


def verif_category() -> str:
    '''This function verifies the expense category.
    '''
    while True:
        category = input('Enter category: ').strip().lower()
        if category in CATEGORIES:
            return category
        else:
            print('Invalid category.')
            print('Choose from:', ', '.join(CATEGORIES))


def add_expense() -> Type_of_purchases:
    '''This function asks the user for an expense.
    '''
    purchase = verif_purchase()
    price = verif_price()
    expense_date = str(date.today())
    category = verif_category()

    return (purchase, price, expense_date, category)


def add_budget() -> float:
    '''This function verifies the validity of the budget.
    '''
    budget_prompt = 'Add your initial budget: '
    while True:
        try:
            budget = float(input(budget_prompt))
            if budget > 0 and math.isfinite(budget):
                return budget
            else:
                print('Invalid budget. Enter a positive number.')
        except ValueError:
            print('Invalid input. Please enter a number.')



def calculate_expenses(filename: str = '') -> float:
    '''Calculates total expenses from SQLite.
    '''
    total_expenses = 0.0
    expenses = get_all_expenses()

    for expense in expenses:
        total_expenses += expense[2]

    return total_expenses


def read_expenses(filename: str = '') -> list[list]:
    '''This function retrieves expenses for app.py.
    '''
    expenses = get_all_expenses()
    result = []

    for expense in expenses:
        result.append(list(expense))

    return result


def calculate_remaining_budget() -> float:
    '''This function calculates the remaining budget.
    '''
    initial_budget = get_budget()
    total_expenses = calculate_expenses()

    return initial_budget - total_expenses


def main() -> None:
    '''This function is the heart of the expense tracker.
    '''
    first_menu()

    while True:
        print('')
        choice = get_choice()

        if choice == 7:
            print('')
            print('Thanks for using the app, see you soon')
            break

        elif choice == 1:
            expense = add_expense()
            save_expense(expense[0], expense[1],
                         expense[2], expense[3])
            print('Expense saved successfully!')

        elif choice == 2:
            budget = add_budget()
            save_budget(budget)
            print('Budget saved successfully!')

        elif choice == 3:
            expenses = get_all_expenses()

            if len(expenses) == 0:
                print('No expenses recorded yet.')
            else:
                for expense in expenses:
                    print(f'{expense[1]} - ${expense[2]:.2f} '
                          f'- {expense[3]} - {expense[4]}')

        elif choice == 4:
            total_expenses = calculate_expenses()
            print(f'Your total expenses are ${total_expenses:.2f}')

        elif choice == 5:
            initial_budget = get_budget()
            print(f'Your initial budget is ${initial_budget:.2f}')

        elif choice == 6:
            remaining_budget = calculate_remaining_budget()
            print(f'Your remaining budget is ${remaining_budget:.2f}')

        print('')
        menu()


if __name__ == "__main__":
    main()
