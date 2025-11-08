class student :
    name = input("Enter the name : ")
    age = int(input("enter the age : "))
    marks = int(input("enter the marks :"))
    def show(self) :
        print("name : ",self.name)
        print("Age  : ",self.age)
        print("marks  : ",self.marks)

s=student()
s.show()