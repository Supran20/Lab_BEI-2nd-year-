#Take the age of a person and test whether they are eligible or not (eligible age=18) 

age=int(input("Enter the age: "))
if age<18:
    print("You're not eligible to vote.")
elif age>=18:
    print("You're eligible to vote.")