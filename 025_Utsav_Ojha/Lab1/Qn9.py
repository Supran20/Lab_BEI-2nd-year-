#Write slope(p1,p2) that returns dy/dx, or None for vertical lines. Also ask the user for two points and print the slope.
def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return None
    return dy / dx

try:
    x1 = float(input("Enter x1: "))
    y1 = float(input("Enter y1: "))
    x2 = float(input("Enter x2: "))
    y2 = float(input("Enter y2: "))
    result = slope((x1, y1), (x2, y2))
    if result is None:
        print("The line is vertical, so the slope is undefined (None).")
    else:
        print("Slope:", result)
except ValueError:
    print("Please enter one number at each prompt.")
