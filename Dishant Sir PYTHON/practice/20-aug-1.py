# Write a Python program to find a list of integers with exactly 
# two occurrences of nineteen
# 	 and at least three occurrences of five.  count 
# 	Return True otherwise False.
# 	Input:
# 	[19, 19, 15, 5, 3, 5, 5, 2]
# 	Output:
# 	True
# 	Input:
# 	[19, 15, 15, 5, 3, 3, 5, 2]
# 	Output:
# 	False

l1=[19,19,15,5,3,5,1,2]

for i in l1 :
    if l1.count(19)==2 and l1.count(5)==3 :
        print("true")
    break

    
    
    
        


