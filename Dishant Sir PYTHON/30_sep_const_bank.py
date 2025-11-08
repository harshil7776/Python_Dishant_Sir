class Bank: 
    
    def __init__(self, acc_holder_name, acc_number, balance): 
        self.acc_holder_name = acc_holder_name
        self.acc_number = acc_number
        self.balance = balance  

    def deposit(self, amt):
        self.balance += amt 
        print("Deposited amount is:", amt)
    
    def withdraw(self, amt):
        if self.balance - amt >= 10000: 
            self.balance -= amt
            print("Withdrawn amount is:", amt)
        else:
            print("Not enough balance. Minimum balance of ₹10,000 must be maintained.")
    
    def check_balance(self):
        print("Balance is:", self.balance)
    
    def show(self):
        print("Account holder name is:", self.acc_holder_name)
        print("Account number is:", self.acc_number)
        print("Balance is:", self.balance)

b = Bank("harshil", 7201345780, 90000)

b.show()
b.deposit(10000)
b.withdraw(45000)
b.check_balance()
