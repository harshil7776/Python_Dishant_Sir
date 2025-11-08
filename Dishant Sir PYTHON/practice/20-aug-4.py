# Write a Python program to replace the last value of tuples in a list.

# Sample list: [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
# Expected Output: [(10, 20, 100), (40, 50, 100), (70, 80, 100)]

t1=([10, 20, 40], [40, 50, 60], [70, 80, 90])

l1=list(t1)
print(l1)
for i in l1 :
    t1[0][2]=100 
    t1[1][2]=100 
    t1[2][2]=100 
print(t1)
    