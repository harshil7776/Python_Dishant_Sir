fc=0
n=int(input("enter the number :"))
l1=[]
for i in range(n):
    element =int(input("enter the  element : "))
    l1.append(element)
print(l1)

l2=[]
for i in l1 :
    count=0
    for j in range(1,i+1) :
        if i % j == 0:
            count +=1
    if count == 2 :
        l2.append(i)
print(l2)

        
