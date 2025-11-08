"""
inheritance  : 

1. single  level inheritance 

class a      ==>  base class 

class b (a)  ===>  derived class

2. mulple inheritance            vs     multi level  

class a     ==> base class                class a 

class b    ==> base class                 class b (a)

class c(a,b)   ==> derived class          class c(b)
======================
constructor  : def __init__(self) 

======================
private  : 
class a : 
    __name  
    __age 
    
    def display(self): 
        print(self.__name)
        print(self.__age)
"""

# hirechy  level of inheritance : multiple derivred class inhereit  from same base class.

"""
class a :  

class b(a) : 

class c (a)

class d(a): 
"""

# class student :
#     def __init__(self):
#         self.__name = "harshil"
#         self.__RollNo = 7
#         self.__std = 12

#     def show(self) :
#         print("Name : ",self.__name)
#         print("Roll No : ",self.__RollNo)
#         print("Std : ",self.__std)

# class marks(student) :
#     def __init__(self):
#         super().__init__()
#         self.__eng = 80
#         self.__maths = 90
#         self.__ss = 70

#     def display(self) :
#         print("English : ",self.__eng)
#         print("Maths : ",self.__maths)
#         print("SS : ",self.__ss)

# class sports(student) :
#     def __init__(self):
#         super().__init__()
#         self.name = "Table Tennis"

#     def display1(self) : 
#         print("Name : ",self.name)

# m = marks()


class a : 
    def __init__(self):
        print("Constructor of A (non paramiterised)")
        self.a_data = "data from A class"
    def showA(self) :
        print("Class A method : ",self.a_data)

class b (a) :
    def __init__(self,b_data) :
        super().__init__()
        print("Consructor of B (paramiterised)")
        self.b_data = b_data

    def showB(self):
        print("class B method :",self.b_data)

class c :
    def __init__(self,c_data):
        print("Constructor of C (constructor)")
        self.c_data = c_data

    def showC(self) : 
        print("Class c method : ",self.c_data)

class d(b,c) :
    def __init__(self, b_value,c_value,d_value):
        b.__init__(self,b_value)
        c.__init__(self,c_value)
        self.d_value = d_value

        print("Constructor of D (paramiterised)")

    def showD(self) :
        print("Class D method : ",self.d_value)

obj = d("Value from B " , "value from C","value from D")
print("All details of D class : ")

obj.showA
obj.showB
obj.showC
obj.showD
        


