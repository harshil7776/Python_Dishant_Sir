"""
input  : using  function sorted 2 value. 

l1= [[1,5], [0,2], [3,4]]
output  : [[0,2], [3,4],[1,5]]
"""
"""
l1= [[1,5], [0,2], [3,4]]

def sort_l1() :
"""
#===========================
"""
def d1(l1):
    return l1[0]

l1= [[1,5], [0,2], [3,]]
result= sorted(l1,key=d1)
print(result)
]"""
#==============================


# 1. Write a Python program to sort a list of tuples using Lambda.

# Original list of tuples:
# [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]
# Sorting the List of Tuples:
# [('Social sciences', 82), ('English', 88), ('Science', 90), ('Maths', 97)]

"""
l1 = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]

result = sorted(l1,key = lambda x : x[1])
print(result)
"""

"""
input  : ["php","java","c","python","maam"]
output : ["php","maam"]
print the output in palindrome = reverse...
"""
# l1= ["php","java","c","python","maam"]

# result = list(filter(lambda x : x[: : -1] == x , l1))
# print(result)
"""
l1=[12,2,3,4,5,45,7,9]

a=list(map(lambda x : x **2,l1))
print(a)
"""
#================================================
"""
Write a Python program to reverse strings in a given list of string values using lambda.

Original lists:
['Red', 'Green', 'Blue', 'White', 'Black']
Reverse strings of the said given list:
['deR', 'neerG', 'eulB', 'etihW', 'kcalB']
"""
# l1=['Red', 'Green', 'Blue', 'White', 'Black']

# result = list(map(lambda x : x[ : : -1],l1))
# print(result)

"""
Original list of dictionaries :
[{'make': 'Nokia', 'model': 216, 'color': 'Black'}, {'make': 'Mi Max', 'model': '2', 'color': 'Gold'}, {'make': 'Samsung', 'model': 7, 'color': 'Blue'}]
Sorting the List of dictionaries :
[{'make': 'Nokia', 'model': 216, 'color': 'Black'}, {'make': 'Samsung', 'model': 7, 'color': 'Blue'}, {'make': 'Mi Max', 'model': '2', 'color': 'Gold'}]
"""

l1=[{'make': 'Nokia', 'model': 216, 'color': 'Black'}, {'make': 'Mi Max', 'model': '2', 'color': 'Gold'}, {'make': 'Samsung', 'model': 7, 'color': 'Blue'}]

result = sorted(l1,key=lambda x : x['color'])
print(result)