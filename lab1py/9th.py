def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]

    if dx == 0:
        return None
    else:
        return dy / dx

p1 = (2, 3)
p2 = (4, 7)

print("Slope =", slope(p1, p2))