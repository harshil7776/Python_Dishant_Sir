# 4.result = {'Science': [88, 89, 62, 95, 50], 'Language': [77, 78, 84, 80, 60]}
# Expected Output: [{'Science': 88, 'Language': 77}, {'Science': 89, 'Language': 78}, {'Science': 62, 'Language': 84},
#  {'Science': 95, 'Language': 80}]

# output===>1
"""
result = {'Science': [88, 89, 62, 95, 50], 'Language': [77, 78, 84, 80, 60]}
output = []

for i in range(5) :
    output.append({'Science' : result['Science'][i] , 'Language' : result['Language'][i]})
print(output)
"""
# output===>2
result = {'Science': [88, 89, 62, 95, 50], 'Language': [77, 78, 84, 80, 60]}
subject=[]
marks_list=[]
for subject,marks_list in result.items() :
    subject.append(subject)
    marks_list.append(marks_list)

l1=[]
for i in range(len(marks_list[0])) :
    d2={}
    for j in range(len(subject)) :
        d2[subject[j]] = marks_list[j][i]
    l1.append(d2)
print(l1)

# Write a Python program to drop empty items from a given dictionary.
# Original Dictionary:
# {'c1': 'Red', 'c2': 'Green', 'c3': None}
# New Dictionary after dropping empty items:
# {'c1': 'Red', 'c2': 'Green'}

"""
4.result = {'Science': [88, 89, 62, 95, 50], 'Language': [77, 78, 84, 80, 60]}
Expected Output: [{'Science': 88, 'Language': 77}, {'Science': 89, 'Language': 78}, {'Science': 62, 'Language': 84}, {'Science': 95, 'Language': 80}]
task  :2 Write a Python program to drop empty items from a given dictionary.
Original Dictionary:
{'c1': 'Red', 'c2': 'Green', 'c3': None}
New Dictionary after dropping empty items:
{'c1': 'Red', 'c2': 'Green'}
Dishant Shah
2:49 PM
Original list:
[('yellow', 1), ('blue', 2), ('yellow', 3), ('blue', 4), ('red', 1)]

Grouping a sequence of key-value pairs into a dictionary of lists:
{'yellow': [1, 3], 'blue': [2, 4], 'red': [1]}
task  :4A Python Dictionary contains List as a value. Write a Python program to update the list values 
 in the said dictionary.
Original Dictionary:
{'Math': [88, 89, 90], 'Physics': [92, 94, 89], 'Chemistry': [90, 87, 93]}
Update the list values of the said dictionary:
{'Math': [89, 90, 91], 'Physics': [90, 92, 87], 'Chemistry': [90, 87, 93]}
"""