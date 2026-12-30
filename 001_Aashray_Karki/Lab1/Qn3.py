#Given a point (x,y),print which quadrant it is in (or whether it lies on an axis)
x=int(input("Enter the value of x:"))
y=int(input("Enter the value of y:"))
if x==0 and y==0:
    print(f"The point ({x},{y}) lies on origin")
elif x==0:
    print(f"The given point ({x},{y}) lies on Y-axis")
elif y==0:
    print(f"The given point ({x},{y}) lies on X-axis")
elif x>0 and y>0:
    print(f"The given point ({x},{y}) lies on first quadrant")
elif x<0 and y<0:
    print(f"The given point ({x},{y}) lies on third quadrant")
elif x>0 and y<0:
    print(f"The given point ({x},{y}) lies on fourth quadrant")
elif x<0 and y>0:
    print(f"The given point ({x},{y}) lies on second quadrant")