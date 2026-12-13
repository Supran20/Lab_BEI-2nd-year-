def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    if x2 - x1 == 0:
        return None

    return (y2 - y1) / (x2 - x1)


p1 = (2, 3)
p2 = (4, 7)

result = slope(p1, p2)

if result is None:
    print("Vertical line: Slope is undefined")
else:
    print("Slope =", result)