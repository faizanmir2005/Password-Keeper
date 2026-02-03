password_saved_list = []

while True:
    print("\n----- PASSWORD KEEPER -----")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Delete Password")
    print("5. Exit")

    user = int(input("Enter your choice: "))

    if user == 1:
        app = input("App/Website name: ")
        username = input("Username: ")
        password = input("Password: ")

        password_saved_list.append([app, username, password])
        print("Password saved successfully!")

    elif user == 2:
        if not password_saved_list:
            print("No passwords saved.")
        else:
            for data in password_saved_list:
                print("\nApp:", data[0])
                print("Username:", data[1])
                print("Password:", data[2])
                print("------------")

    elif user == 3:
        ask = input("Enter app/website to search: ")
        found = False

        for data in password_saved_list:
            if data[0] == ask:
                print("Username:", data[1])
                print("Password:", data[2])
                found = True
                break

        if not found:
            print("Website not found.")

    elif user == 4:
        ask = input("Enter app/website to delete: ")
        found = False

        for data in password_saved_list:
            if data[0] == ask:
                password_saved_list.remove(data)
                print("Password deleted successfully!")
                found = True
                break

        if not found:
            print("Website not found.")

    elif user == 5:
        print("Exiting Password Keeper. Bye 👋")
        break

    else:
        print("Invalid choice. Try again.")
