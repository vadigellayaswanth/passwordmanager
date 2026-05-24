password = input("Enter the master password: ")

if password == "hi":

    def view():
        try:
            with open("passwords.txt", "r") as f:
                for line in f:
                    name, passwrd = line.strip().split("|")
                    print(f"Name: {name}, Password: {passwrd}")
        except FileNotFoundError:
            print("No passwords stored yet.")

    def add():
        name = input("Enter the name: ")
        passwrd = input("Enter the password: ")

        with open("passwords.txt", "a") as f:
            f.write(name + "|" + passwrd + "\n")

    while True:
        mode = input("View or Add password? (view/add) or q to quit: ").lower()

        if mode == "q":
            break
        elif mode == "view":
            view()
        elif mode == "add":
            add()
        else:
            print("Invalid option")

else:
    print("Invalid master password")