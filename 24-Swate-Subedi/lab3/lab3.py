import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1

    x, y = x1, y1
    points = [(x, y)]

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x = x + lx
                p = p + 2 * dy
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dy - 2 * dx
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y = y + ly
                p = p + 2 * dx
            else:
                x = x + lx
                y = y + ly
                p = p + 2 * dx - 2 * dy
            points.append((x, y))

    return points


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham_line(x1, y1, x2, y2)
print("Plotted Points:", points)

x_vals = [pt[0] for pt in points]
y_vals = [pt[1] for pt in points]

plt.plot(x_vals, y_vals, marker='o', color='blue')
plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()


""" Q.2
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    lx = 1 if x2 > x1 else -1
    ly = 1 if y2 > y1 else -1

    x, y = x1, y1
    points = [(x, y)]

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx):
            if p < 0:
                x += lx
                p += 2 * dy
            else:
                x += lx
                y += ly
                p += 2 * dy - 2 * dx
            points.append((x, y))
    else:
        p = 2 * dx - dy
        for _ in range(dy):
            if p < 0:
                y += ly
                p += 2 * dx
            else:
                x += lx
                y += ly
                p += 2 * dx - 2 * dy
            points.append((x, y))

    return points


plt.figure(figsize=(6, 6))

size = 8

for y in range(size + 1):
    pts = bresenham_line(0, y, size, y)
    plt.plot(
        [pt[0] for pt in pts],
        [pt[1] for pt in pts],
        color='black',
        linewidth=1.5
    )

for x in range(size + 1):
    pts = bresenham_line(x, 0, x, size)
    plt.plot(
        [pt[0] for pt in pts],
        [pt[1] for pt in pts],
        color='black',
        linewidth=1.5
    )

plt.title("8x8 Chessboard Grid (Bresenham's Line Algorithm)")
plt.xlim(-0.5, size + 0.5)
plt.ylim(-0.5, size + 0.5)

plt.gca().set_aspect('equal', adjustable='box')

plt.xticks(range(size + 1))
plt.yticks(range(size + 1))

plt.show()
"""
