#9 Write a Python function slope(p1, p2) that returns dy/dx, or None for a vertical line.

def slope(p1, p2):

    if p2[0] == p1[0]:
        return None

    else:
        return (p2[1] - p1[1]) / (p2[0] - p1[0])


p1 = (2, 3)
p2 = (4, 7)

print("Slope =", slope(p1, p2))