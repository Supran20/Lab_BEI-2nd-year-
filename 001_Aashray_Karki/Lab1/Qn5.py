#Print the sum of all the numbers from 1 to n (user input)
n=int(input("Enter the number:"))
total=0
for i in range(1,n+1):
    total+=i
print(f"The total sum from 1 to {n} is:",total)
