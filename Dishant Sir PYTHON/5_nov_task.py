"""
Write a Python program that prompts the user to enter numbers and stops only
 when the user enters “stop”. After this, 
print the minimum even, maximum even, average of even number, minimum odd,
 maximum odd, average of odd   
number from among all the numbers entered by the user.
 Example: input and output
 enter number or q for'stop:'-1
 enter number or q for'stop:'-5
 enter number or q for'stop:'9
 enter number or q for'stop:'2
 enter number or q for'stop:'4
 enter number or q for'stop:'6
 enter number or q for'stop:'stop
 Output:
 for even 6 2 4.0 (max, min, avg)
 for odd 9 -5 1.0 (max, min, avg)
"""
# odd_number = []
# even_number = []
# l1=[]
# while True :
#     n = input("Enter number or q for stop : ")
#     if n == 'quit' :
#         if len(l1) == 0 :
#             print("Exit")

#         else : 
#             minimum = min(l1)
#             maximum = max(l1)
#             average = sum(l1) / len(l1)

#             print("min = ",minimum)
#             print("max = ",maximum)
#             print("avg = ",average)
#         break
#     else :
#         n = int(n)
#         if n % 2 == 0 :
#             even_number.append(n)
#         else : 
#             odd_number.append(n)
#         l1.append(n)

#==========================================================================
"""
Write a python program to print all numbers between 1 and 100 (including 1 and 100) that are both, Disarium and 
Harshad numbers.
 A number is said to be a Disarium number when the sum of its digit raised to the power of their respective positions 
becomes equal to the number itself.
 For example, 175 is a Disarium number as follows:
 11+ 72 + 53 = 1+ 49 + 125 = 175
 A harshad number is a number that is divisible by the sum of its digits. E.g., the number 18 is a harshad number, because 
the sum of the digits 1 and 8 is 9 (1 + 8 = 9), and 18 is divisible by 9.
"""

# disarium number : 

for i in range(1,101) :
    temp = i
    digits = str(temp)
    length = len(digits)
    sum = 0

    while temp > 0 :
        r = temp % 10
        sum = sum + r ** length
        temp = temp // 10
        length = length - 1

    if sum == i :
        print(i,end=" ")
        




