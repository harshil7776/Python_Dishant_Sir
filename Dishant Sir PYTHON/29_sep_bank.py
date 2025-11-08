"""class bank : 
    acc_holder_name="saumya"
    acc_number =7201345780 
    balance =90000  

    def generate_pin(self) :
        pin = input("Enter the pin : ")
        attempt = 0
        while attempt <3 :
            re_pin = input("Re-enter the pin : ")

            if pin == re_pin :
                self.pin = re_pin
                print("pin set successfully...")
                return
            else :
                attempt+=1
                print("Wrong pin...")
        print("too many attempts...")
        exit()

    def depsoit(self,amt):
        self.balance +=amt 
        print("deposited amount is  :",amt)
    
    def withdraw(self,amt):
        if self.balance -amt >=10000: 
            self.balance -=amt
            print("withdrawed amount is  :",amt)
        else :
            print("not enough balance")
    
    def check_balance(self):
        print("balance is  :",self.balance)
    
    def show(self):
        print("account holder name is  :",self.acc_holder_name)
        print("account number is  :",self.acc_number)
        print("balance is  :",self.balance)

b=bank()
if b.generate_pin(): 
    b.show()
    b.depsoit(10000)
    b.withdraw(45000)
    b.check_balance()
"""

#===================================

class bank : 
    def __init__(self):
        self.balance = 75000
        self.username = ""
        self.paaword = ""

    def signup(self) :
        self.username = input("Enter a username : ")
        self.paaword = input("Enter password : ")
        print("Signup successfully...")

    def login(self) :
        name = input("Enter the username :")
        passwrd = input("Enter the password : ")

        if self.username == name and self.paaword == passwrd :
            print("Welcome ",self.username)
            return True
        else :
            print("Invalid try again...")
            return False
        
    def deposite(self,amt) :
        self.balance += amt 
        print("Deposited amount : ",amt)

    def withdraw(self,amt) :
        if self.balance - amt >= 10000 :
            self.balance -= amt
            print("Withdrawn amount : ",amt)
        else :
            print("Not enough balance...")

    def check_balance(self) :
        print("Balance is : ",self.balance)
    
b = bank()
b.signup()

if b.login() :
    while True :
        print("\nChoose option...")
        print("\n1.Deposite")
        print("\n2.Withdraw")
        print("\n3.Check balance")
        print("\n4.Exit")

        choice = input("Enter your choice : ")




