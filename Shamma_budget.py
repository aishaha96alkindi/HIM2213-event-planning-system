def get_amount(message):
    while True:
        try:
            amount = float(input(message))
            if 0 <= amount < float('inf'):
                return amount
            print('Please enter a valid non-negative amount.')
        except ValueError:
            print('Please enter a number.')


def budget_management():
    events = {}

    while True:
        print('\n--- Budget Management ---')
        print('1. Set event budget')
        print('2. Add expense')
        print('3. View total expenses')
        print('4. View remaining budget')
        print('5. View budget report')
        print('6. Exit')
        choice = input('Enter your choice: ')

        if choice == '6':
            print('Exiting Budget Management.')
            break

        if choice not in ['1', '2', '3', '4', '5']:
            print('Invalid choice. Try again.')
            continue

        name = input('Enter event name: ').strip()
        if not name:
            print('Event name cannot be empty.')
            continue

        if choice == '1':
            budget = get_amount('Enter budget (AED): ')
            if name not in events:
                events[name] = {'budget': budget, 'expenses': []}
            else:
                events[name]['budget'] = budget
            print('Budget saved successfully.')
        elif name not in events:
            print('Please set a budget for this event first.')
            continue
        elif choice == '2':
            expense_name = input('Enter expense name: ').strip()
            if not expense_name:
                print('Expense name cannot be empty.')
                continue
            amount = get_amount('Enter expense amount (AED): ')
            events[name]['expenses'].append((expense_name, amount))
            print('Expense added successfully.')

        event = events[name]
        total = sum(amount for expense_name, amount in event['expenses'])
        remaining = event['budget'] - total

        if choice == '3':
            print(f'Total expenses: {total:.2f} AED')
        elif choice == '4':
            print(f'Remaining budget: {remaining:.2f} AED')
        elif choice == '5':
            print(f'\nBudget report for {name}')
            print(f'Budget: {event["budget"]:.2f} AED')
            for expense_name, amount in event['expenses']:
                print(f'{expense_name}: {amount:.2f} AED')
            print(f'Total expenses: {total:.2f} AED')
            print(f'Remaining budget: {remaining:.2f} AED')

        if remaining < 0:
            print('Warning: Expenses have exceeded the budget!')


if __name__ == '__main__':
    budget_management()
