#Write slope (p1,p2) that returns dy/dx or None for a vertical line. 

def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return None
    return dy / dx

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

p1 = (x1, y1)
p2 = (x2, y2)

print("Slope =", slope(p1, p2))