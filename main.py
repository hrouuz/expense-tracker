import math
Type_of_purchases = tuple[str, float]



def first_menu() -> None:
    ''' This function prints the first menu for the expense tracker.
    '''
    print('-------This is an Expense Tracker app-------')
    print('This expense tracker lets you add expenses and a budget and you can')
    print('see all the expenses and the remaining budget for the month.')
    print('1. Add expense')
    print('2. Add initial budget')
    print('3. View expenses')
    print('4. View total expenses')
    print('5. View initial budget')
    print('6. View remaining budget')
    print('7. Exit')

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
    '''This function asks for a valid menu choice (1–7)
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
    '''This function verify the validity of the price.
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
            
def add_expense() -> tuple[str,float]:       
    return (verif_purchase(),verif_price())

def add_budget() -> float:
    '''This function verify the validity of the budget.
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

def add_to_file(filename: str, expense: Type_of_purchases) -> None:
    '''This function adds one expense to a file.
    '''
    purchase = expense[0]
    price = expense[1]

    with open(filename, 'a') as fhandle:
        fhandle.write(purchase + ',' + str(price) + '\n')
        
def calculate_expenses(filename: str) -> float:
    '''This function calculates the total expenses made.
    '''
    total_expenses = 0.0

    try:
        with open(filename, 'r') as fhandle:
            for line in fhandle:
                list_of_expenses = line.strip().split(',')

                try:
                    total_expenses += float(list_of_expenses[1])

                except (ValueError, IndexError):
                    print('Invalid expense record skipped.')

    except FileNotFoundError:
        return 0.0

    return total_expenses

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
            add_to_file('expenses.csv', expense)
            
        elif choice == 3:
            try:
                with open('expenses.csv', 'r') as fhandle:
                    if fhandle.read().strip() == '':
                        print('No expenses recorded yet.')
                    else:
                        fhandle.seek(0)
                        for line in fhandle:
                            line = line.strip().split(',')
        
                            try:
                                print(f'{line[0]} - ${float(line[1]):.2f}')
        
                            except (ValueError, IndexError):
                                print('Invalid expense record skipped.')
        
            except FileNotFoundError:
                print('No expenses recorded yet.')
        
        elif choice == 4:
            total_expenses = calculate_expenses('expenses.csv')
            print(f'Your total expenses are ${float(total_expenses):.2f}')
            
        elif choice == 2:
            with open('Budget.txt', 'w') as fhandle:
                budget = add_budget()
                fhandle.write(str(budget))
                
        elif choice == 5:
            try:
                with open('Budget.txt', 'r') as fhandle:
                    print(f'${float(fhandle.read()):.2f}')
            except (ValueError, FileNotFoundError):
                print('No budget set yet.')
                
        elif choice == 6:
            total_expenses = calculate_expenses('expenses.csv')
            
            try:
                with open('Budget.txt', 'r') as fhandle:
                    remaining_budget = float(fhandle.read()) - total_expenses
        
            except (ValueError, FileNotFoundError):
                print('No budget. Please set an initial budget first.')
        
            else:
                print(f'Your remaining budget is ${remaining_budget:.2f}')
                    
        print('')
        menu()
        
main()