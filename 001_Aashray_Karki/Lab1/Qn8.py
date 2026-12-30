#Write is_even(n) that returns true or false.
n=int(input("Enter a number: "))
def is_even(n):
    return n % 2 == 0

print(is_even(n))