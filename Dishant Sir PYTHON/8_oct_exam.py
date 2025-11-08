"""
l1 = [[10, 20, 40], [40, 50, 60], [70, 80, 90]]

for i in l1 :
    print(i)
    i[2]=100
print(l1)
"""
#================================================================
"""
Write a python program that prompts the user to enter numbers and stops only when the use enter “QUIT” . After this 
print sum  and average of the numbers, minimum and maximum number from given numbers entered by user.
 Note: you are not allowed to use any built in structures like, list ,tuple etc. or any  builtin function like min, max  etc.
 For 
 Example:  Input:  4,1,5,”QUIT”
 Output:
 Sum=10
 Average=3.333
 Minimum number=1
 Maximum number=5
"""
"""count = 0
sum = 0
avg = 0
while True :
    no = input("enter the number : ")

    if no == "QUIT" :
        break

    no = int(no)
    sum = sum + no
    count += 1
    avg = sum / no
    count += 1

print("Sum : ",sum)
print("avg : ",avg)
"""



















"""
Write a program that enters a single digit integer number and produces all possible 6-digit numbers for which the product 
of their digits is equal to the entered number.
 Example: "number" → 2
 •111112 → 1 * 1 * 1 * 1 * 1 * 2 = 2
 •111121 → 1 * 1 * 1 * 1 * 2 * 1 = 2
 •111211 → 1 * 1 * 1 * 2 * 1 * 1 = 2
 •112111 → 1 * 1 * 2 * 1 * 1 * 1 = 2
 •121111 → 1 * 2 * 1 * 1 * 1 * 1 = 2
 •211111 → 2 * 1 * 1 * 1 * 1 * 1 = 2
"""
"""
n = int(input("Enter number of rows : "))

for i in range(1,n+1) :
    print("*" * i,end="")

    print(" "*(2*(n-i)),end="")

    print("*"*i)

for i in range(n,0,-1) :
    print("*"*i,end="")

    print(" " * (2 * (n-i)),end="")

    print("*"*i)
    
"""



"""
i=0
def change(i):
   i=i+1
   return i
change(1)
print(i)
"""




