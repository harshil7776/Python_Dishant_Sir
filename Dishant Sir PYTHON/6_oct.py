"""d1={"phy" :[89,90,92,78],
    "maths":(55,90,78,56),
    "com" :["shain","remo","maam","harshil"]
    }
print(d1)
"""
"""
for i , j in d1.items() :
    if i == "phy" :
        print(i,j)
"""
"""
for i , j in d1.items() :
    if i == "maths" :
        print(j)
"""
"""
for i , j in d1.items() :
    if i == "phy" : 
        j.append(55)
        print(j)
"""
"""
for i , j in d1.items() :
    if i == "com" :
        print(i,j)
"""
"""
for i in d1["com"] :
    if i == i[ : : -1] :
        print(i)
"""


# print only those name  whose marks is  greater than 85.
"""
d2 ={"students":{"harshil":90,"shalin":89,"saumya":78,"om":91,"het":99}}

for i , j in d2["students"].items() :
    if j > 85 :
        print(i)

"""

# Print key having the longest string value.
# input  : d3 = {"n1": "hello", "n2": "programming", "n3": "AI"}
# output : n2

"""
d3 = {"n1": "hello", "n2": "programming", "n3": "AI"}

max_len = 0
max_key = ""

for i , j in d3.items() : 
    if len(j) > max_len :
        max_len = len(j)
        max_key = i
print(max_key)

"""
# Find all keys whose values are lists containing even numbers.
# d1 = {"a": [1, 3, 5], "b": [2, 4, 6], "c": [7, 9, 11]} 
# ouput  : b
"""
d1 = {"a": [1, 3, 5], "b": [2, 4, 6], "c": [7, 9, 11]} 

for i , j in d1.items() :
    # print(j)
    if j[0] % 2 == 0 or j[1] % 2 == 0 or j[2] % 2 == 0 :
        print(i)
"""

# output  : 
# maths: 80.0
# science: 85.33333333333333
# english: 81.0

"""
marks = {
    "maths": [80, 90, 70],
    "science": [88, 76, 92],
    "english": [78, 85, 80]
}

for i , j in marks.items() :
    print(sum(j)/3)
"""

# Count total vowels in all string values in dictionary.
# d3 = {"one": "apple", "two": "banana", "three": "grapes"}
# output  : 9
"""
d3 = {"one": "apple", "two": "banana", "three": "grapes"}

count = 0
for j in d3.values() :
        for i in j.lower() :
                if i in 'aeiou' :
                    count+=1
print(count)

"""
#=====================================================================
# task :1 
"""
ask user to enter the  string and  remove  the  duplicate  vowel in string. 

input  :  my name is meet. 
output  : my name is met. 

"""

# s = "My nameE is maeeta".lower()
# result = []

# l = s.split()

# for i in l:
#     ans=""
#     for j in i:
#         if i.count(j) > 1 and j.lower() in 'aeiou' and j in ans:
#             continue
#         ans+=j

#     result.append(ans)

# result_string = " ".join(result)
# print(result_string)


"""
================================================
"""
#=============================================================
# Write a Python program to convert a list of multiple integers into a single integer.
# Sample list: [11, 33, 50]
# Expected Output: 113350
"""
l1 = [11, 33, 50]
a = int("".join(map(str,l1)))
print(a)
"""

# Write a Python program to insert a given string at the beginning of all items in a list.
# Sample list : [1,2,3,4], string : emp
# Expected output : ['emp1', 'emp2', 'emp3', 'emp4']
"""
l1 = [1,2,3,4]
s = "emp"
l2 = []

for i in l1 :
    l2.append(s+str(i))
print(l2)
"""
# #==================================
# Write a Python program to convert a pair of values into a sorted unique array.
# Original List:  [(1, 2), (3, 4), (1, 2), (5, 6), (7, 8), (1, 2), (3, 4), (3, 4), (7, 8), (9, 10)]
# Sorted Unique Data: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

"""
l1 = [(1, 2), (3, 4), (1, 2), (5, 6), (7, 8), (1, 2), (3, 4), (3, 4), (7, 8), (9, 10)]
s = set()

for i , j in l1 :
    s.add(i)
    s.add(j)
print(list(s))

"""
#====================================
# Write a program to reverse a list without using [::-1] or reverse()."""
# """l1=[1,2,3,4]

l1=[1,2,3,4]

