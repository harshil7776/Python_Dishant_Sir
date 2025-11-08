# ask user to enter the string  and store  in to the dict . 
# input  :"mississiappi" 
# output :{"m" :1 ,"i" :4,"s" :4 ,"p" :2, "a" :1}
"""
string = input("Enter the name : ")
d1={}

size = len(string)

for i in string :
    count =0
    for j in string :
        if j==i :
            count+=1
    d1[i] = count

print(d1)
    
"""

# Merge Two Python Dictionaries 
# input : d1 = {'a': 100, 'b': 200}
# d2 = {'x': 300, 'y': 200} 
# ouptut : {'x': 300, 'y': 200, 'a': 100, 'b': 200}
"""
d1 = {'a': 100, 'b': 200}
d2 = {'x': 300, 'y': 200} 

d1.update(d2)
print(d1)
"""

# input  :  "dishant dipakkumar shah
# output  : d.d.shah
"""
str="Harshil BharatKumar Thakkar"

s1=(str[0])
s2=(str[8])
s3=(str[20:])
print(f"{s1}.{s2}.{s3}")
"""

# ask user to  enter the  two string and  interchange  the  first three letter . 

# input  1 :color 
# input  2 :full

# output :1 fulor 
# oupput :2 coll

"""
s1 = input("Enter the name 1: ")
s2 = input("Enter the name 2: ")

a = s2[0:3] + s1[3: ]
b = s1[0:3] + s2[3:]
print(a)
print(b)
"""

# home work : 

# input  :1 
# Original dictionary: sort by value asc to desc 

# d1 = {'name1': 'Theodore', 'name2': 'Mathew', 'name4': 'Roxanne', 'name3': 'David'}
# output : {'name3': 'David', 'name2': 'Mathew', 'name4': 'Roxanne','name1': 'Theodore'}

d1 = {'name1': 'Theodore', 'name2': 'Mathew', 'name4': 'Roxanne', 'name3': 'David'}
d2={}
li=list(d1.values())

for i in range(len(li)) :
    for j in range(i+1 , len(li)) :
        