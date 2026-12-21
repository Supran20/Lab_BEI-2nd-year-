#Print the multiplication table of a number entered by the user. 

num=int(input("Enter a number whose multiplication table is to be printed: "))
i=1
for i in range(1,11):
    print(f"{num}*{i}=",num*i)
    i+=1
    