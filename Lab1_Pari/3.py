#3 Write a Python program that, given a point (x, y), prints which quadrant it is in (or whether it lies on an axis).

x = float(input("Enter x: "))
y = float(input("Enter y: "))

if x > 0 and y > 0:
    print("First Quadrant")
elif x < 0 and y > 0:
    print("Second Quadrant")
elif x < 0 and y < 0:
    print("Third Quadrant")
elif x > 0 and y < 0:
    print("Fourth Quadrant")
elif x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
else:
    print("X-axis")
