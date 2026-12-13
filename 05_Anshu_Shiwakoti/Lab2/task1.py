import math
import matplotlib.pyplot as plt


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    if abs(dx) > abs(dy):
        steps = abs(dx)
    else:
        steps = abs(dy)

    if steps == 0:
        return [(x1, y1)]

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1
    points = []
    for i in range(steps + 1):
        # round to the nearest whole number
        points.append((math.floor(x + 0.5), math.floor(y + 0.5)))
        x = x + x_inc
        y = y + y_inc
    return points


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



lines = [
    (0, 0, 36, 30),
    (0, 0, 36, 6),
    (0, 0, 30, 5),
    (0, 0, 36, 10),
    (0, 0, 30, 36),
    (0, 0, 20, 20),    
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

dda_count = 0
bld_count = 0
different = 0

for (x1, y1, x2, y2) in lines:
    d_points = dda(x1, y1, x2, y2)
    b_points = bresenham(x1, y1, x2, y2)

    dda_count = dda_count + len(d_points)
    bld_count = bld_count + len(b_points)

    for p in d_points:
        if p not in b_points:
            different = different + 1
            ax1.scatter(p[0], p[1], s=40, marker="s", color="red")

    ax1.scatter([p[0] for p in d_points], [p[1] for p in d_points],
                s=15, marker="s", color="blue")
    ax2.scatter([p[0] for p in b_points], [p[1] for p in b_points],
                s=15, marker="s", color="green")

ax1.set_title("DDA algorithm (red = pixel different from Bresenham)")
ax2.set_title("Bresenham's algorithm")
for ax in (ax1, ax2):
    ax.grid(True)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

fig.suptitle("Pixels plotted: DDA = " + str(dda_count) +
             ", Bresenham = " + str(bld_count) +
             ", different pixels = " + str(different))
plt.show()