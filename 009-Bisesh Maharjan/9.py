
def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1
    if dx == 0:
        return None
    return dy / dx


x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

result = slope((x1, y1), (x2, y2))

if result is None:
    print("The line is vertical, so the slope is undefined (None).")
else:
    print(f"The slope is: {result}")