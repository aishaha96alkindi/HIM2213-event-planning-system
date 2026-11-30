from aishah_events import event_menu
from fatima_guest import guest_menu
from Shamma_budget import budget_management
from amal_tasks import task_management
from ramayel_reports import reports_menu


def main_menu():
    while True:
        print("\n========================================")
        print(" EVENT PLANNING AND MANAGEMENT SYSTEM")
        print("========================================")
        print("1. Event Management")
        print("2. Guest Management")
        print("3. Budget Management")
        print("4. Task Management")
        print("5. Reports and Search")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            event_menu()

        elif choice == "2":
            guest_menu()

        elif choice == "3":
            budget_management()

        elif choice == "4":
            task_management()

        elif choice == "5":
            reports_menu()

        elif choice == "6":
            print("Thank you for using the Event Planning System.")
            break

        else:
            print("Invalid choice. Please choose from 1 to 6.")


main_menu()
