# Write a Python program to get the second largest number from a list.
# 	input  : [1,2,3,4,10,9,6,7]
# 	output : 9

n=int(input("enter the number :"))
l1=[]
for i in range(n):
    element =int(input("enter the  element : "))
    l1.append(element)    
l1.sort()
print(l1[-2])



