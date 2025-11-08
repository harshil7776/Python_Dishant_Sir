"""start = int(input("enter the starting number : "))
end = int(input("enter the ending number : "))

for i in range(start,end+1) :
    sum=0
    temp=i
    for digit in str(temp):
        
        f=1
        for j in range(1,int(digit)+1) :
            f = f * j

        sum = sum + f
    
if sum==temp :
    print(i,end=" ")"""

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

for i in range(start, end + 1):
    sum = 0
    temp = i
    for digit in str(temp):
        f = 1
        for j in range(1, int(digit) + 1):
            f = f * j
        sum = sum + f
    
    if sum == temp:  
        print(i, end=" ")