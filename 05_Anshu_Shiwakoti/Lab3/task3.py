
import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    if x2 > x1:
        lx = 1
    else:
        lx = -1
    if y2 > y1:
        ly = 1
    else:
        ly = -1

    x = x1
    y = y1
    points = [(x, y)]

    if dx > dy:
        p = 2 * dy - dx
        for k in range(dx):
            x = x + lx
            if p < 0:
                p = p + 2 * dy
            else:
                y = y + ly
                p = p + 2 * dy - 2 * dx
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for k in range(dy):
            y = y + ly
            if p < 0:
                p = p + 2 * dx
            else:
                x = x + lx
                p = p + 2 * dx - 2 * dy
            points.append((x, y))
    return points


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham(x1, y1, x2, y2)

plt.figure(figsize=(7, 6))
plt.xlim(min(x1, x2) - 1, max(x1, x2) + 1)
plt.ylim(min(y1, y2) - 1, max(y1, y2) + 1)
plt.grid(True)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Bresenham's line (animated)")

for (x, y) in points:
    plt.scatter(x, y, s=60, marker="s", color="blue")
    plt.title("Plotting pixel (" + str(x) + ", " + str(y) + ")")
    plt.pause(0.3)       

plt.title("Done! Total pixels: " + str(len(points)))
plt.show()
