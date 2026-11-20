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
    
def main() -> None:
    '''This function is the heart of the expense tracker.
    '''
    first_menu()
    purchases: list[Type_of_purchases] = []

    while True:
        print('')

        choice_prompt = 'Choose an option (1-7): '

        while True:
            try:
                choice = int(input(choice_prompt))

                if choice in [1, 2, 3, 4, 5, 6, 7]:
                    break
                else:
                    print('Invalid option. Choose a number between 1 and 7.')

            except ValueError:
                print('Invalid input. Please enter a number.')

        if choice == 7:
            print('')
            print('Thanks for using the app, see you soon')
            break

        elif choice == 1:
            purchase_prompt = 'Add your purchase: '
            price_prompt = 'Add the price for that purchase: '
            
            while True:
                try:
                    purchase = input(purchase_prompt)
                    
                    if purchase != '':
                        break
                    else:
                        print('Invalid purchase.')
                
                except ValueError:
                    print('Invalid input. Please enter a number.')
                
            while True:
                try:
                    price = float(input(price_prompt))

                    if price > 0:
                        break
                    else:
                        print('Invalid price. Enter a positive number.')

                except ValueError:
                    print('Invalid input. Please enter a number.')

            purchases.append((purchase, price))

        menu()