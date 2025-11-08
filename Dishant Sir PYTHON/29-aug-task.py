"""
task  :4 take list from user append all element in list and print pelindorme word in list  
         input : ["java", "python", "php","cpp","flutter","maam"]
         output :  ['php','maam']
# """
# n = int(input("Enter the number of element to store in list : "))
# l1=[]

# for i in range(n):
#     a=input("Enter the string / word : ")
#     l1.append(a)
# print(l1)

# l2=[]

# for i in l1 :
#     if str(i) == i[ : : -1]:
#         l2.append(i)
# print(l2)
"""
task  :2 take list from user append all element in list and print longest word in list  
         input : ["java", "python", "php","cpp","flutter"]
         output :  flutter
"""

# n = int(input("Enter the number of element to store in list : "))
# l1 = []
# for i in range(n):
#     a = input("Enter the string / word : ")
#     l1.append(a)
# print(l1)

# # ["java", "python", "php","cpp","flutter"]

# s2=""
# for i in l1:
#     if len(i) > len(s2):
#         s2=i
# print(s2)

"""
Write a Python program to find the length of a given list of non-empty strings.
	Input:
	['cat', 'car', 'fear', 'center']
	Output:
	[3, 3, 4, 6]
	Input:
	['cat', 'dog', 'shatter', 'donut', 'at', 'todo', '']
	Output:
	[3, 3, 7, 5, 2, 4, 0]
"""

# n = int(input("Enter the number of element to store in list : "))
# l1=[]
# l2=[]

# for i in range(n):
#     a=input("Enter string / character : ")
#     l1.append(a)
# size = 0

# for i in l1 :
#     size = len(i)
#     l2.append(size)

# print(l2)


"""
Write a Python program to count the number of strings from a given list of strings. 
	The string length is 2 or more and the first and last characters are the same.
	
	Sample List : ['abc', 'xyz', 'aba', '1221']
	Expected Result : 2
"""

# l1= ['abc', 'xyz', 'aba', '1221']
# count = 0
# for i in l1:
#     if len(i) >= 2:
#         if i[0] == i[-1] :
#             count += 1

# print(count)

"""
Write a Python program to find strings in a given list containing a given substring.
Input:
[(ca,('cat', 'car', 'fear', 'center'))]
Output:
['cat', 'car']
Input:
[(o,('cat', 'dog', 'shatter', 'donut', 'at', 'todo', ''))]
Output:
['dog', 'donut', 'todo']
"""

l1=[(('cat', 'car', 'fear', 'center'))]
s = 'ca'

l2=[]

for i in l1[0]:
    if s in i:
        l2.append(i)
print(l2)



