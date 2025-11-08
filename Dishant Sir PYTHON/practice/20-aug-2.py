# Write a Python program that accepts a list of integers and calculates the length and the 
# 	fifth element. Return true if the 
# 	length of the list is 8 and the fifth element occurs thrice in the said list.
# 	Input:
# 	[19, 19, 15, 5, 5, 5, 1, 2]
# 	Output:
# 	True
# 	Input:
# 	[19, 15, 5, 7, 5, 5, 2]
# 	Output:
# 	False

l1=[19,15,5,7,5,5,2,6]
count =0
x = 0
x= len(l1)
if x == 8 :
    for i in l1 :
        i5 = l1[4]
        if i == i5 :
            count += 1
    if count == 3 :
            print(True)
    else :
            print(False)
