def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]

    if dx == 0:
        return None

    return dy / dx

print(slope((2, 3), (4, 7)))
print(slope((2, 3), (2, 8)))