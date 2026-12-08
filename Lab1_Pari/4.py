#4 Write a Python program to print the multiplication table of a number entered by the user.

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)