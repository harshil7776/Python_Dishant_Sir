"""
Create a login system. Input username and password. Check if they match predefined values. Also:
Block login after 3 wrong attempts
Show "Account locked" after 3 failed tries
"""

username = "harshil"
password = 7776

for attempts in range(1,4) :    
    username = input("enter username : ")
    password = int(input("enter password :"))
    if  username == "harshil"  and password == 7776 :
        print("Login successful")
        break
    else :
        print("Invalid...")
    
    
