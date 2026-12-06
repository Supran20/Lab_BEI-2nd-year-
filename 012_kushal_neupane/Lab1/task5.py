n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    total += i

print(f"Sum = {total}")
# Alternative using built-in function: print(f"Sum = {sum(range(1, n + 1))}")