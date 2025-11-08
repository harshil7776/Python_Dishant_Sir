"""
l1= [[1,2,3],
     [4,5,6],
     [7,8,9]]

for i in range(len(l1)) :
    print(f"row {i+1} sum = {sum(l1[i])}")

for i in range(3):
    colsum=0
    for j in range(3) :
        colsum += l1[j][i]
    print(f"col {j+1} sum = {colsum}")
"""
# task 2: 
"""
input  : l1 = [[1,2] , [3,0] , [2,1]]  second value sort and print the list. 

ouput : l1= [[3,0], [2,1] , [1,2]]
"""
# l1 = [[1,2] , [3,0] , [2,1]]
# n=len(l1)
# l1.sort()
# print(l1)
# for i in range(n) :
#     for j in range(i+1,n,-2):
#         print(l1)
# l1.reverse()
# print(l1)

l1 = [[1,2] , [3,0] , [2,1]]

for i in range(2):
        if l1[i][1] > l1[i+1][1] :
            l1[i] , l1[i+1] = l1[i+1] , l1[1]
print(l1)

