class employees : 
    def __init__(self):
        self.data ={}
        print("base class constructor  called ...")
        
class employeesDB(employees):   # single level inheritance 
    def add(self):
        id =int(input("enter the  employee id : "))
        name =input("enter the  employee name : ")
        salary =int(input("enter the  employee salary : "))
        self.data[id]=[name,salary]
        print("data added successfully ...")

class employeesoperation(employeesDB):  # multi level inheritance
    def delete_emp(self):
        id =int(input("enter the  employee id  you want to delete: "))# 1 
        if id  in self.data:
            del self.data[id]
            print("data deleted successfully ...")
        else :
            print("data not found ...") 
    def update_emp(self):
        id =int(input("enter the  employee id  you want to update: "))
        if id  in self.data:
            name =input("enter the  employee new name : ")
            salary =int(input("enter the  employee new salary : "))
            self.data[id]=[name,salary]
            print("data updated successfully ...")
        else :
            print("data not found ...")

class serach_display():
    def serach(self):
        id =int(input("enter the  employee id  you want to serach: "))
        if id  in self.data:
            print(f" name : {self.data[id][0]}, salary : {self.data[id][1]}")
        else :
            print("data not found ...")
            
    def display_all(self):
        print("===========all employee data ===========")
        for i ,j in self.data.items():
            print(f" id : {i} , name : {j[0]} , salary : {j[1]}")

class emp_manag_system(employeesoperation,serach_display):  # multi ple 
    def __init__(self):
        super().__init__()  # base  class constructor  called ...
        # employees.__init__(self)

while True :
    uname = "harshil7776"
    upwd = 7776

    username = input("Enter username: ")
    password = int(input("Enter password: "))

    if username == uname and upwd == password :
        print("Login successful...")
        obj =emp_manag_system() 
        
        print("============employee management system ===========")    
        print("1.add")
        print("2.delete")
        print("3.update")
        print("4.serach")
        print("5.display all")
        print("6.exit")
            
        choice =int(input("enter your choice : "))
        if choice==1:
                obj.add()
        elif choice==2:
                obj.delete_emp()
        elif choice==3:
                obj.update_emp()
        elif choice==4:
                obj.serach()
        elif choice==5:
                obj.display_all()
        elif choice==6:
                print("thanks for using ...")
                break 
        else :
                print("invalid choice")
                break

    else:
        print("Login failed...")
        break


