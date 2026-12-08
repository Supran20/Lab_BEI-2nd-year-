#Print the sum of all numbers from 1 to n (user input). 

n=int(input("Enter n: ")) 
sum=0
for i in range(1,n+1):
    sum=sum+i
print("Sum = ",sum)