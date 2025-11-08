class Watch : 
    def __init__(self) :
        self.name1 = "Harshil"
        print("Watch time is..02:00A.M")

class Phone(Watch) :
    def __init__(self,name):
        self.name = "har"
        print("Phone time is..3:00P.M")


class SmartDevice(Phone) :
    def __init__(self):
        Phone.__init__(self)
        Watch.__init__(self)
        print("smart device")
s = SmartDevice()
# p = Phone()





        