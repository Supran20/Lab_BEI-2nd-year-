#Given a point (x, y), print which quadrant it is in (or whether it lies on an axis).
x = float(input("Enter the x-coordinate: "))
y = float(input("Enter the y-coordinate: "))

if x > 0 and y > 0:
    print("The point lies in the first quadrant.")
elif x < 0 and y > 0:
    print("The point lies in the second quadrant.")
elif x < 0 and y < 0:
    print("The point lies in the third quadrant.")
elif x > 0 and y < 0:
    print("The point lies in the fourth quadrant.")
elif x == 0 and y == 0:
    print("The point lies at the origin.")
elif x == 0:
    print("The point lies on the y-axis.")
else:
    print("The point lies on the x-axis.")
