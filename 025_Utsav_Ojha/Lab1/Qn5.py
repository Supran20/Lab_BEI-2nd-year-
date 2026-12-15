#Print the sum of all numbers from 1 to n (user input).
n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    sum += i
print("The sum of all numbers from 1 to", n, "is:", sum)