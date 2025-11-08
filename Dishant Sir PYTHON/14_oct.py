"""
p=0
n=1
for i in range(0,10) : 
    a = p + n
    p = n
    n = a
    i+=1
    print(a , end=" ")

"""

# n = int(input("Enter num :"))
# n1=0
# n2=1
# res=0

# for i in range(n):
#     print(n1,end=" ")  # 0 1 1 2
#     res = n1+n2  # res =1  2 3
#     n1 = n2     # n1 =1   1 2
#     n2=res      # n2 =1  2 3


n = int(input("Enter no : "))
def fibo(n) :
    n1=0 
    n2=1
    for i in range(n) :
        print(n1,end=" ")
        res = n1+n2
        n1=n2
        n2=res
fibo(n)
