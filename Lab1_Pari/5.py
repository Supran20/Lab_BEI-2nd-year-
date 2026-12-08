#5 Write a Python program to print the sum of all numbers from 1 to n (user input).

n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)