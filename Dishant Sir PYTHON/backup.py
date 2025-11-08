'''
Write a Python program to find a list of integers with exactly two occurrences of nineteen
	 and at least three occurrences of five.  count 
	Return True otherwise False.
	Input:
	[19, 19, 15, 5, 3, 5, 5, 2]
	Output:
	True
	Input:
	[19, 15, 15, 5, 3, 3, 5, 2]
	Output:
	False'''
"""
l1=[19, 15, 15, 5, 3, 3, 5, 2]
print(l1.count(19)==2 and l1.count(5)>=3)

"""
# task  : 1  hint  convert  list : 
"""
input  : l1=(1,2,3,4,54)
output  : l1=(1,2,3,4,54,"vishal")
"""
"""
t1=(1,2,3,4,5,6)
l1=list(t1)
print(l1)
l1.append("harshil")
t1=tuple(l1)
print(t1)"""

"""t1=(1,2,3,[6,7,8],10)
t1[3].append
"""
l1=["aarav","harshil"] 

for i in range(3):
    d2 =dict.fromkeys(l1,100+i)
print(d2)

