"""
 Royal Kids Bank : Design a Banking App in python that has the following functionalities:- User can:- ◆OPEN ACCOUNT by username and password of his choice. 
On Opening account, his initial balance will be ₹ 25,000/-. Once he opens account, he can login by re-entering the same username & password. ◆LOGIN is compulsory 
to perform any task such as withdrawal, deposit or balance check. If the user name or password do not match, he can not Login. Once he is logged in, he can do as many
 transactions as he wants. He needs to Logout after he finishes all the transactions ◆DEPOSIT will enable user to deposit amount of money of his choice. His balance 
 should be updated after the task completes. ◆WITHDRAW will enable user to withdraw amount of money of his choice. The only condition is that his balance at any point 
 can not go less than ₹10,000/-. If this can happen after his withdrawal, your program must not allow that transaction. His balance should be updated after the task 
 completes. ◆CHECK BALANCE will show the latest updated balance to user. 
◆LOGOUT will exit the user from the program You should use these functions in your program: login(), deposit(), withdraw(), checkBalance() 
"""
"""
accounts = {}
logged_in_user = None

def open_account(account_type):
    global accounts
    username = input("Enter the username: ")
    if username in accounts:
        print("Account already exists...")
        return
    password = input("Enter the password: ")
    # Initial balance 25,000
    accounts[username] = {"password": password, "balance": 25000, "type": account_type}
    print(f"{account_type.capitalize()} account created successfully!")

def login():
    global logged_in_user
    username = input("Enter the username: ")
    password = input("Enter the password: ")
    if username in accounts and accounts[username]["password"] == password:
        logged_in_user = username
        print("Login successful...")
    else:
        print("Login failed...")

def deposit():
    global logged_in_user
    if logged_in_user is None:
        print("You are not logged in...")
        return
    amount = int(input("Enter the amount you want to deposit: "))
    accounts[logged_in_user]["balance"] += amount
    print(f"Deposit successful! New Balance: ₹{accounts[logged_in_user]['balance']}")

def withdraw():
    global logged_in_user
    if logged_in_user is None:
        print("You are not logged in...")
        return
    amount = int(input("Enter the amount you want to withdraw: ₹"))
    account_type = accounts[logged_in_user]["type"]

    if account_type == "saving":
        if accounts[logged_in_user]["balance"] - amount >= 10000:
            accounts[logged_in_user]["balance"] -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance! Minimum 10,000 must remain.")

    elif account_type == "current":
        overdraft = 5000
        if accounts[logged_in_user]["balance"] - amount >= overdraft:
            accounts[logged_in_user]["balance"] -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance! Minimum 5,000 must remain.")

def check_balance():
    global logged_in_user
    if logged_in_user is None:
        print("You are not logged in...")
        return
    print(f"Your current balance is: {accounts[logged_in_user]['balance']}")

def logout():
    global logged_in_user
    if logged_in_user:
        print("Goodbye! Thank you for using Royal Kids Bank.")
        logged_in_user = None
    else:
        print("You are not logged in.")

def main():
    while True:
        print("\n==========================")
        print("Welcome to Royal Kids Bank")
        print("==========================")
        print("1. Open Saving Account")
        print("2. Open Current Account")
        print("3. Login")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            open_account("saving")
        elif choice == "2":
            open_account("current")
        elif choice == "3":
            login()

            if logged_in_user:
                while True:
                    print("\n---- Bank Menu ----")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Logout")

                    user_choice = input("Enter your choice: ")
                    if user_choice == "1":
                        deposit()
                    elif user_choice == "2":
                        withdraw()
                    elif user_choice == "3":
                        check_balance()
                    elif user_choice == "4":
                        logout()
                        break
                    else:
                        print("Invalid choice. Please try again...")
        elif choice == "4":
            print("Thank you for using Royal Kids Bank. Have a nice day!")
            break
        else:
            print("Invalid choice. Please try again...")

if __name__ == "__main__":
    main()
"""

# HW : 
#     VEHICLE MANAGEMENT SYSTEM

# 1. add == > create a vehicle 
# 2. delete == > delete a vehicle
# 3. update == > update a vehicle
# 4. search == > search a vehicle
# 5. display == > display all the vehicles
# 6. exit == > exit the program

# use list  ==> []
# menu driven :  

vehicles = []

def add_veh() :
    veh_name = input("Enter vehicle name : ")
    veh_type = input("Enter vehicle type : ")
    veh_id = input("Enter vehicle id :")
    veh = {"name": veh_name , "type" : veh_type}
    vehicles.append(veh)
    print("vehicle added successfully....")

def delete_veh() :
    veh_id = input("Enter vehicle id : ")
    for veh in vehicles : 
            vehicles.remove(veh)
            print("Vehicle deleted successfully...")
            return
    print("Vehicle not found...")

def update_veh() :
    veh_id = input("Enter vehicle id to update : ")
    for veh in vehicles : 
        veh1_name = input("Enter new vehicle name :")
        veh1_type = input("Enter new vehicle type :")
        veh["name"] = veh1_name
        veh["type"] = veh1_type
        print("Vehicle updated successfully...")
        return
    print("Vehicle not found...")
 
def search_veh() :
    veh_id = input("Enter vehicle id : ")
    for veh in vehicles :
        if veh["ID"] == veh_id :
            print("\n----Vehicle Found----")





def main() :
    while True :
        print("\n============================")
        print("\nVehicle management system")
        print("\n============================")
        print("1. Add Vehicle")
        print("2. Delete Vehicle")
        print("3. Update Vehicle")
        print("4. Search Vehicle")
        print("5. Display Vehicle")
        print("6. Exit")

        choice = input("Ener your choice :")

        if choice == "1" :
            add_veh()
        elif choice == "2" :
            delete_veh()
        elif choice == "3" :
            update_veh()
        elif choice =="4" :
            search_veh()
        elif choice == "5" :
            break

main() 
