# ask user to enter the  5 students name  and  marks  ans store in to the dict. 
# ketan 90  aarav 89  harshil 88  shalin 99 purva 98 
# output : {"ketan" :90 , "aarav" :89 , "harshil" :88 , "shalin" :99 , "purva" :98}
d1={}

for i in range(3) :
    name = input(f"Enter name {i+1} : ")
    marks = int(input(f"Enter marks : "))
    d1[name] = marks
print(d1)

temp = sorted(d1.values())
print(temp)
d1={}
for name,marks in d1.items() :
    for k in temp :
        if marks==k :
            d1.update()

