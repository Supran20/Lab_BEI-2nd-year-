x = float(input("Enter x: "))
y = float(input("Enter y: "))

if x == 0 and y == 0:
    print("The point lies at the origin.")
elif x == 0 or y == 0:
    print("The point lies on an axis.")
elif x > 0 and y > 0:
    print("The point is in Quadrant I.")
elif x < 0 and y > 0:
    print("The point is in Quadrant II.")
elif x < 0 and y < 0:
    print("The point is in Quadrant III.")
else:
    print("The point is in Quadrant IV.")