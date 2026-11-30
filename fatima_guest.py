# Guest Management
# Uses slide techniques plus input() and while, as approved.
# Data stays in memory during this run only.

def add_guest(guests, name):
    name = name.strip()
    if name == "":
        print("Guest name cannot be empty.")
        return
    for guest in guests:
        if guest["name"] == name:
            print("This guest already exists.")
            return
    guests.append({"name": name, "status": "Pending"})
    print("Guest added:", name)


def show_guests(guests):
    if len(guests) == 0:
        print("The guest list is empty.")
    else:
        for number, guest in enumerate(guests, start=1):
            print(number, guest["name"], "-", guest["status"])


def update_invitation(guests, name, status):
    name = name.strip()
    status = status.strip()
    if status in ["Accepted", "Declined"]:
        for guest in guests:
            if guest["name"] == name:
                guest["status"] = status
                print("Invitation updated:", name, "-", status)
                return
        print("Guest not found.")
    else:
        print("Use Accepted or Declined.")


def delete_guest(guests, name):
    name = name.strip()
    for guest in guests:
        if guest["name"] == name:
            guests.remove(guest)
            print("Guest deleted:", name)
            return
    print("Guest not found.")


def count_confirmed(guests):
    confirmed = []
    for guest in guests:
        if guest["status"] == "Accepted":
            confirmed.append(guest)
    return len(confirmed)


# Interactive menu: input() and while are the two approved additions.
def guest_menu():
    guests = []
    choice = ""

    while choice != "0":
        print("\nGuest Management")
        print("1. Add a guest")
        print("2. View guests")
        print("3. Update invitation status")
        print("4. Delete a guest")
        print("5. Count confirmed guests")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Guest name: ")
            add_guest(guests, name)

        if choice == "2":
            show_guests(guests)

        if choice == "3":
            name = input("Guest name: ")
            status = input("Enter Accepted or Declined: ")
            update_invitation(guests, name, status)

        if choice == "4":
            name = input("Guest name: ")
            delete_guest(guests, name)

        if choice == "5":
            print("Confirmed guests:", count_confirmed(guests))

        if choice == "0":
            print("Program closed.")

        if choice not in ["0", "1", "2", "3", "4", "5"]:
            print("Invalid option. Choose a number from 0 to 5.")


if __name__ == "__main__":
    guest_menu()
if __name__ == "__main__":
    guest_menu()
