#8 Write a Python function is_even(n) that returns True or False.

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

num = int(input("Enter a number: "))

print(is_even(num))