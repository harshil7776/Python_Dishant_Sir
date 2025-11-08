n = int(input("Enter the number: "))
total = 0

for i in range(1, n):  # exclude n itself
    if n % i == 0:
        total += i

if total == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is not a Perfect Number")
