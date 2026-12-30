#Print the multiplication table of the numbers entered by user.
num=int(input("Enter the number:"))
for i in range(1,11):
    print(f"{num}*{i}={num*i}")
    