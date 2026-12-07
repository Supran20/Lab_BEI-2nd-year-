#Given a point (x,y),print which quadrant it is in (or whether it lies on an axis)
x=int(input("Enter the value of x"))
y=int(input("Enter the value of y"))
if x==0 and y==0:
    print("It lies in the origin")
elif x>0 and y>0:
    print("first quardant")
elif x<0 and y>0:
    print("second quardant") 
elif x<0 and y<0:
    print("third quardant")
elif x>0 and y<0:
    print("fourth quardant") 
else:
    print("Point lies on the axis")              
  