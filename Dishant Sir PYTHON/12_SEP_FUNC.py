"""
1.add
2.delete
3.update
4.search
5.display
"""
"""
d1={}

def add_emp() : 
    srno = int(input("Enter the Sr No : "))
    name=input("Enter the name :")
    salary=int(input("Enter the salary : "))
    d1[srno]=[name,salary]
    print("Emp added successfully")

def delete_emp() :
    srno = int(input("Enter the Sr No : "))
    if srno in d1 :
        del d1[srno]
    else :
        print("Emp deleted successfully")

def update_emp() :
    srno = int(input("Enter the Sr No : "))
    if srno in d1 :
        name= input("Enter the name :")
        salary = int(input("Enter the salary :"))
        d1[srno] = [name,salary]
        print("Emp updated successfully")
    else :
        print("Emp not found")

def search_emp() :
    srno = int(input("Enter the srno : "))
    if srno in d1 :
        print("Emp found",d1[srno])
    else :
        print("Emp not found")

def display_emp() :
    for i in d1 :
        print("srno",i)
        print("name",d1[i][0])
        print("salary",d1[i][1])

while True :
    print("1.add emp")
    print("2.delete emp")
    print("3.update emp")
    print("4.search emp")
    print("5.display emp")
    print("6.Exit")
    choice=int(input("enter the choice :"))

    match choice :
        case 1: 
            add_emp()
        case 2:
            delete_emp()
        case 3:
            update_emp()
        case 4:
            search_emp()
        case 5:
            display_emp()
        case 6:
            break
        case _:
            print("Invalid choice...")
            break
        
print(d1)
"""
"""
add_emp()
add_emp()
print(d1)
update_emp()
print(d1)
delete_emp()
print(d1)
"""

