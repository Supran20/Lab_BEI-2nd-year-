#Given a point (x,y), print which quadrant it is in (or whether it lies on an axis) 

x=int(input("Enter the value of x: "))
y=int(input("Enter the value of y: "))

if x==0 and y==0:
    print("It lies in the origin.")
elif x==0:
    print("It lies on the y-axis.")
elif y==0:
    print("It lies on the x-axis.")
elif x>0 and y>0:
    print("It lies in the 1st quadrant.")
elif x<0 and y>0:
    print("It lies in the 2nd quadrant.")
elif x<0 and y<0:
    print("It lies in the 3rd quadrant.")
else:
    print("It lies in the 4th quadrant.")