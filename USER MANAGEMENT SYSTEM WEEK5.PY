users = []

while True:
    print("\nUSER MANAGEMENT SYSTEM\nMAIN MENU:")
    print("1. Show users")
    print("2. Add User")
    print("3. Update User")
    print("4. Delete User")
    print("5. Exit")

    choice = input("Select an option (1-5):")

    if choice == "1":
        print("\nList of Users:")
        if not users:
            print("The list is currently empty.")
        else:
            for index, name in enumerate(users):
                print(users)
    elif choice == '2':
        new_user = input("Enter name to add: ")
        users.append(new_user)
        print(f"User '{new_user}' Add Successfully!")
    
    elif choice == '3':
        if not users:
            print("Nothing to update!")
        else:
            idx = int(input("Enter the index number to update: "))
            if 0 <= idx < len(users):
                old_name = user[idx]
                new_name = input(f"Enter new name for {old_name}:")
                user[idx] = new_name
                print("User updated")
            else:
                print("Invalid Index.")

    elif choice == '4':
        if not users:
            print("Nothing to delete.")
        else:
            index = int(input("Enter the index to delete:"))
            if 0 <= idx < len(users):
                removed = user.pop(idx)
                print(f"Users '{Removed}' deleted.")
            else:
                print("Invalid index.")

    elif choice == "5":
        print("Exit the program.")
        break
    else:
        print("Invalid choice. Please try again.")
    
