contacts = {}

def show_menu():
    print("\nContact Book")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. View All")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone

    elif choice == "2":
        name = input("Enter name: ")
        print(contacts.get(name, "Not found"))

    elif choice == "3":
        name = input("Enter name: ")
        contacts.pop(name, None)

    elif choice == "4":
        for name, phone in contacts.items():
            print(name, ":", phone)

    elif choice == "5":
        break

    else:
        print("Invalid choice")