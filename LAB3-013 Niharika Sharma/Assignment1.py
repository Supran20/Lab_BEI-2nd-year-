#Draw the same set of lines with both DDA and BLD algorithms and compare their visual differences. 

import matplotlib.pyplot as plt

# DDA Algorithm
def DDA(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1
    points = []

    for i in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return points


# Bresenham Line Drawing Algorithm
def BLD(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy
    points = []

    while True:
        points.append((x1, y1))

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

    return points


# Taking input from user
n = int(input("Enter the number of lines: "))

lines = []

for i in range(n):
    print(f"\nEnter coordinates for Line {i+1}:")
    x1 = int(input("Enter x1: "))
    y1 = int(input("Enter y1: "))
    x2 = int(input("Enter x2: "))
    y2 = int(input("Enter y2: "))

    lines.append((x1, y1, x2, y2))


# Plotting both algorithms
fig, axes = plt.subplots(n, 2, figsize=(12, 5*n))

if n == 1:
    axes = [axes]

for i, (x1, y1, x2, y2) in enumerate(lines):

    dda_points = DDA(x1, y1, x2, y2)
    bld_points = BLD(x1, y1, x2, y2)

    for ax, points, title in [
        (axes[i][0], dda_points, "DDA Algorithm"),
        (axes[i][1], bld_points, "BLD Algorithm")
    ]:

        x = [p[0] for p in points]
        y = [p[1] for p in points]

        ax.scatter(x, y, s=100, marker='s')
        ax.plot(x, y, linestyle='--', alpha=0.5)

        ax.set_title(title)
        ax.set_xlabel("X-axis")
        ax.set_ylabel("Y-axis")

        ax.set_xticks(range(min(x1,x2)-1, max(x1,x2)+2))
        ax.set_yticks(range(min(y1,y2)-1, max(y1,y2)+2))

        ax.grid(True)
        ax.set_aspect('equal')

    print(f"\nLine {i+1}: ({x1},{y1}) to ({x2},{y2})")
    print("DDA pixels:", dda_points)
    print("BLD pixels:", bld_points)
    print("Different pixels:", set(dda_points) ^ set(bld_points))


plt.tight_layout()
plt.show()

