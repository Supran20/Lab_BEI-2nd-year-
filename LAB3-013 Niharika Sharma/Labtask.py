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

    points = []

    x = x1
    y = y1

    if dx > dy:
        Po = 2 * dy - dx
        for i in range(dx + 1):
            points.append((x, y))
            if Po < 0:
                x += lx
                Po += 2 * dy
            else:
                x += lx
                y += ly
                Po += 2 * dy - 2 * dx
    else:
        Po = 2 * dx - dy
        for i in range(dy + 1):
            points.append((x, y))
            if Po < 0:
                y += ly
                Po += 2 * dx
            else:
                x += lx
                y += ly
                Po += 2 * dx - 2 * dy

    return points


def plot_line(points, x1, y1, x2, y2):
    x_values = [p[0] for p in points]
    y_values = [p[1] for p in points]

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.plot([x1, x2], [y1, y2], "r--", linewidth=1, label="Ideal line")  # red
    ax.scatter(
        x_values,
        y_values,
        marker="o",
        s=120,
        color="royalblue",
        label="Bresenham pixels",
    )
    plt.title("Bresenham's Line Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.xticks(range(min(x1, x2) - 1, max(x1, x2) + 2))
    plt.yticks(range(min(y1, y2) - 1, max(y1, y2) + 2))
    plt.legend()
    plt.show()


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

pts = bresenham(x1, y1, x2, y2)
print("Points: ", pts)
plot_line(pts, x1, y1, x2, y2)
