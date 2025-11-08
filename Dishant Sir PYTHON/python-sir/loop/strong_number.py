n = int(input("enter the number : "))
digits = len(str(n))
sum = 0
temp=n
for i in range(digits) :
    h = n % 10
    f = 1
    for j in range(1,h+1):
        f = f * j
        
    sum = sum + f
    n = n//10

if sum == temp:
    print("is strong number..")
else :
    print("Not strong number..")


