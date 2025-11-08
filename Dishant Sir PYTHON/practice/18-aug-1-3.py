# take list from user append all element in list and print pelindorme num in list 
 
#          input : [121 , 131 , 123 ,145 , 789 ]
#          output :  [121,131]

n = int(input("enter the number : "))
l1=[]
for i in range(n):
    element =int(input("enter the  element : "))
    l1.append(element) 
sum=0
l2=[]
for i in l1: 
    temp=i
    r= temp % 10
    sum = (sum*10) + r
    temp = temp // 10
    if  sum == i:
        l2.append(i)
print(l2)


