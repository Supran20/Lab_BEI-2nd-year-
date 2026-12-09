
x=int(input("enter x:"))
y=int(input("enter y:"))
if x>0 and y>0:
    print("first quadrant")
elif x<0 and y>0:
    print("second quadrant")
elif x<0 and y<0:
    print("third quadrant") 
elif x>0 and y<0:
    print("fourth quadrant")   
elif x!=0 and y==0:
    print("y axis")
elif x==0 and y!=0:
    print("x axis") 
else:
    print("origin")