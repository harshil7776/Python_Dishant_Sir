# Write a Python program to filter the height and width of students, 
# which are stored in a dictionary using lambda.

# Original Dictionary:
# {'Cierra Vega': (6.2, 70), 'Alden Cantrell': (5.9, 65), 
# 'Kierra Gentry': (6.0, 68), 'Pierre Cox': (5.8, 66)}
# Height> 6ft and Weight> 70kg:
# {'Cierra Vega': (6.2, 70)}

"""
d1 = {'Cierra Vega': (6.2, 70), 'Alden Cantrell': (5.9, 65), 
      'Kierra Gentry': (6.0, 68), 'Pierre Cox': (5.8, 66)}

a = dict(filter(lambda x : (x[1][0] > 6 ) and (x[1][1]>=70),d1.items()))
print(a)
"""
# Write a Python program to remove all elements from a given list present 
# in another list using lambda.

# Original lists:
# list1: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# list2: [2, 4, 6, 8]
# Remove all elements from 'list1' present in 'list2:
# [1, 3, 5, 7, 9, 10]


"""
l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
l2 = [2, 4, 6, 8]
l3 = list(filter(lambda x : x not in l2,l1))
print(l3)
"""
# Write a Python program to find numbers divisible by nineteen or thirteen from a list of numbers using Lambda.

# Orginal list:
# [19, 65, 57, 39, 152, 639, 121, 44, 90, 190]
# Numbers of the above list divisible by nineteen or thirteen:
# [19, 65, 57, 39, 152, 190]
"""
l1 = [19, 65, 57, 39, 152, 639, 121, 44, 90, 190]
a = list(filter(lambda x : x  % 19 == 0 or x % 13 == 0 , l1))
print(a)
"""

# Write a Python program to sort each sublist of strings in a given list of lists using lambda. 
# Original list:
# [['green', 'orange'], ['black', 'white'], ['white', 'black', 'orange']]

# After sorting each sublist of the said list of lists:
# [['green', 'orange'], ['black', 'white'], ['black', 'orange', 'white']]
"""
l1 = [['green', 'orange'], ['black', 'white'], ['white', 'black', 'orange']]

a = list(map(lambda x : sorted(x),l1))
print(a)
"""
# print(r.choice([1,2,3,4,5,"purva"]))

#===========================================
# game : rock  paper  scissor
"""import random as r

userscore = 0
computerscore = 0

choice = ['rock' , 'paper' , 'scissor']

while True :
    print("1.Rock\n2.Paper\n3.Scissor")
    user = input("Enter your choice :")
    computer = r.randint(1,3)
    print("Computer choice : ",computer)

    if user == computer :
        print("It's a draw...")
    elif (user == 1 and computer == 3) or (user == 3 and computer == 2) or (user == 2 and computer == 1) :
        userscore += 1
        print("You win this round....")
    else : 
        computerscore += 1
        print("Computer Wins this round...")


"""

d1={}
d1.a













