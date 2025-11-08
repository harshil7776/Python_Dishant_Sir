# input  : "i am going  to goa next month."
# output  : first "o" index number is  :6
#           second "o" index number is  :12
#           third "o" index number is  :15
#           fourth "o" index number is  :24

# s1="i am going to goa next month."

# print(s1.index("o"))
# print(s1.index("o",7))
# print(s1.index("o",14))
# print(s1.index("o",17))

# for i in range(len(s1)):
#     if s1[i]=="o":
#         print(i)

# task  :2 
# change the  second "r" with "@" .
# hint :  slicing +  replace 

# input : restart 
# output : resta@t
"""
s1="restart"
s2=s1[0]
s1=(s1.replace( "r","@"))
print(f"{s2}{s1[1:]}")
"""

#task : 3

# ask user to enter the string and  first  and  last space with underscore (_). 
# hint :  slicing +  replace

# input : my name is harshil thakkar and i am master of table tennis.
# output :my_name is harshil thakkar and i am master of table_tennis.

s1="my name is harshil thakkar and i am master of table tennis."


# Write a python program that take one input string and in output count the no of words,
# Find No of letters in String,Find the longest word in the String.
# For Example:-
# Input:-This is the python program
# Output:-No of Words=5
# 	    No of letters=26(including whitespace)
# 	    Longest Word=program

s = "This is a new day,go and find people for...abcdefghil"
words = s.split()
num_words = len(words)
num_letter = len(s)
longest_word = max


































