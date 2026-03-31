usernameb = "boss"
passwordb = "boss"

usernamem = "manage"
passwordm =  "manage"

usernamee = "employee"
passworde = "employee"

role = ["Boss", "Manager", "Employee"]



def login():
    print("-------Boss Login System---------")
    print("1. Boss")
    print("2. Manager")
    print("3. Employee")
    print("4. Exit")
    print("-"*25)

def show_menu(role):
    if role == "Boss":
        print("\n--- Boss Menu ---")
        print("1. View all reports")
        print("2. Manage employees")
        print("3. Approve budgets")
    elif role == "Manager":
        print("\n--- Manager Menu ---")
        print("1. Assign tasks")
        print("2. Review team progress")
    elif role == "Employee":
        print("\n--- Employee Menu ---")
        print("1. View assigned tasks")
        print("2. Update task status")

def login_system():
    choice = int(input("Choose between(1-4):"))
    attempts = 0
    print()


    if choice == 1:
        print("You chosed Boss.")
        print()
        print("-"*20)

    
        while attempts < 3:
            username1 = input("Enter your username:")
            password1 = input("Enter your password:")

            if username1 == usernameb and password1 == passwordb:
                print("Login Successful. Welcome to the System.")
                break
                
            else:
                attempts += 1
                print(f"Invalid Password or Username \nAttempts Left: {3-attempts}")
                print("-"*20)
        
                if attempts ==3:
                    print("Too many attempts failed. Your account have been locked temporarily.")
                    print("Please Try again after 24 hrs.")
                           
    elif choice == 2:
        print("You chosed Manager.")
        print()
        print("-"*20)

        while attempts < 3:
            username2 = input("Enter your username:")
            password2 = input("Enter your password:")

            if username2 == usernamem and password2 == passwordm:
                print("Login Successful. Welcome to the System.")
                break
            else:
                attempts += 1
                print(f"Invalid Password or Username.\n Please Try Again.\n Attempts Left:  {3 - attempts}")
                print("-"*20)
                
                if attempts == 3:
                    print("Too many attempts failed. Your account have been locked temporarily.")
                    print("Please Try again after 24 hrs.")
                    

    elif choice == 3:
        print("You chosed Employee.")
        print()
        print("-"*20)

        while attempts < 3:
            username3 = input("Enter your username:")
            password3 = input("Enter your password:")

            if username3 == usernamee and password3 == passworde:
                print("Login Successful. Welcome to the System.")
                break
            else:
                attempts += 1
                print(f"Invalid Password or Username.\n Attempts Left: {3 - attempts}")
                print("-"*20)
            
                if attempts == 3:
                    print("Too many attempts failed. Your account have been locked temporarily.")
                    print("Please Try again after 24 hrs.")
                
    else:
        print("You have successfully logout!")

login()
login_system()
show_menu(role)