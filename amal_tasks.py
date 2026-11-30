from datetime import datetime
def task_management():
    tasks = []

    print("Task Management System")

    while True:
        task_name = input("Enter task name: ")
        deadline = input("Enter task deadline (DD/MM/YYYY): ")

        task = {
            "name": task_name,
            "deadline": deadline,
            "status": "Not Completed"
        }

        tasks.append(task)

        again = input("Do you want to add another task? (yes/no): ")

        if again == "no":
            break

    print("Task added successfully!")
    print("\nAll Tasks:")

    for task in tasks:
        print("Task Name:", task["name"])
        print("Deadline:", task["deadline"])
        print("Status:", task["status"])
        print("--------------------")

        print("\nDo you want to mark the task as completed?")
        answer = input("Enter yes or no: ")

        if answer == "yes":
            task["status"] = "Completed"
            print("Task marked as completed!")
        else:
            print("Task is still not completed")

        print("Current Status:", task["status"])

    print("\nOverdue Tasks:")

    today = datetime.today()

    for task in tasks:
        deadline_date = datetime.strptime(task["deadline"], "%d/%m/%Y")

        if deadline_date < today and task["status"] == "Not Completed":
            print("Overdue:", task["name"])


if __name__ == "__main__":
    task_management()
