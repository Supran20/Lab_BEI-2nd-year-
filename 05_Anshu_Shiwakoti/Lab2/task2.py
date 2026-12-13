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


size = 10          
start = 5          
end = start + 8 * size

all_points = []

for i in range(9):
    pos = start + i * size
    # horizontal line
    all_points = all_points + bresenham(start, pos, end, pos)
    # vertical line
    all_points = all_points + bresenham(pos, start, pos, end)

xs = [p[0] for p in all_points]
ys = [p[1] for p in all_points]

plt.figure(figsize=(7, 7))
plt.scatter(xs, ys, s=8, marker="s", color="black")
plt.title("Chess board outline using Bresenham's algorithm")
plt.gca().set_aspect("equal")
plt.axis("off")
plt.show()