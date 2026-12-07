#multiplication table
num=int(input("Enter a number whose table you want:"))
i=1
for i in range(1,11):
    print(f"{num}*{i}=",num*i)
    i+=1