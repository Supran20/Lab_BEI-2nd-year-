a=int(input("Type the horizontal value:"))
b=int(input("Type the vertical value:"))
if a>0 and b>0:
    print("The point is in Quadrant 1")
elif a<0 and b>0:
    print("The point is in Quadrant 2")
elif a<0 and b<0:
    print("The point is in Quadrant 3")
elif a>0 and b<0:
    print("The point is in Quadrant 4")
elif a!=0 and b==0:
    print("The point is on the X-axis")
elif a==0 and b!=0:
    print("The point is on the Y-axis")
else:
    print("The point is at the center (0,0)")