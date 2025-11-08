n = int(input("enter the number :"))
digits = len(str(n))
sum = 0
mul =1
dup = n

for i in range(digits) :
    temp = n % 10
    sum = sum + temp
    mul = mul * temp
    n = n // 10

if sum == mul :
    print(dup,"is twin number..")
else :
    print(dup,"is not twun number.")
 
