# HIM2213-event-planning-system
Python console application for event planning and management
Event Planning and Management System

What the App DoesL: Our app is a Python console application that helps users plan and manage events.
The app has five main parts:
- Event Management: add, view, edit, delete, save and load events.
- Guest Management: add guests, view guests, update invitation status, delete guests and count confirmed guests.
- Budget Management: set a budget, add expenses, view total expenses and check the remaining budget.
- Task Management: add tasks, set deadlines, update task status and check overdue tasks.
- Reports and Search: search for events, sort events and view event reports.

How to Run the App
- Keep all the Python files in the same folder.
- Run main.py.
- The main menu will appear.
- Enter a number from 1 to 6.
- Choose the section you want to use.
- Choose Exit when you are finished.

Python Concepts Used
Variables and Data Types
- aishah_events.py - add_event() uses strings to store the event name, date, location and type.
- aishah_events.py - edit_event() uses int for the event number.
- Shamma_budget.py - get_amount() uses float for budget and expense amounts.
- ramayel_reports.py - search_event() uses the Boolean variable found.

Strings and String Methods
- aishah_events.py - add_event() uses .strip().
- aishah_events.py - load_events() uses .split().
- ramayel_reports.py - search_event() uses .strip() and .lower().

If, Elif and Else
- main.py - main_menu() uses if, elif and else for the menu choices.
- aishah_events.py - event_menu() uses if, elif and else.
- Shamma_budget.py - budget_management() uses conditions for the budget menu.

For Loops
- aishah_events.py - view_events() uses a for loop to display events.
- fatima_guest.py - show_guests() uses a for loop to display guests.
- ramayel_reports.py - event_report() uses a for loop to display event information.

While Loops
- main.py - main_menu() uses a while loop to keep the main menu running.
- aishah_events.py - event_menu() uses a while loop.
- Shamma_budget.py - budget_management() uses a while loop.
- fatima_guest.py - guest_menu() uses a while loop.

Lists
- aishah_events.py - the events list stores events.
- fatima_guest.py - guest_menu() uses a guest list.
- amal_tasks.py - task_management() uses a task list.
- Shamma_budget.py - budget_management() uses a list to store expenses.

Dictionaries

- aishah_events.py - add_event() stores each event in a dictionary.
- fatima_guest.py - add_guest() stores guest information in a dictionary.
- Shamma_budget.py - budget_management() stores budget information in a dictionary.
- amal_tasks.py - task_management() stores task information in a dictionary.

Functions with Parameters and Return Values
- Shamma_budget.py - get_amount(message) has a parameter and returns the amount.
- fatima_guest.py - count_confirmed(guests) has a parameter and returns the number of confirmed guests.
- ramayel_reports.py - load_events() returns the list of events.

Error Handling
- aishah_events.py - edit_event() and delete_event() use try and except.
- aishah_events.py - load_events() handles FileNotFoundError.
- Shamma_budget.py - get_amount() handles invalid number input.
- amal_tasks.py - task_management() handles an invalid date format.

File Input and Output
- aishah_events.py - save_events() saves event information to events.txt.
- aishah_events.py - load_events() loads event information from events.txt.
- ramayel_reports.py - load_events() reads event information from events.txt.

Advanced Concepts Used
Searching and Sorting
- ramayel_reports.py - search_event() searches for an event by name.
- ramayel_reports.py - sort_events() sorts events by name.

Tuples
- Shamma_budget.py - budget_management() stores each expense as a tuple containing the expense name and amount.
