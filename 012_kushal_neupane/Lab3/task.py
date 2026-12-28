import matplotlib.pyplot as plt


def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    # General integer decision parameter (works for all octants)
    p = 2 * dy - dx if dx >= dy else 2 * dx - dy

    print()
    print("dx =", dx, "dy =", dy, "sx =", sx, "sy =", sy)
    print()

    print("k", "p", "plot", sep="\t")
    print("-" * 28)

    x, y = x1, y1
    points = [(x, y)]
    k = 0
    print(k, p, (x, y), sep="\t")

    if dx >= dy:
        while x != x2:
            k += 1
            if p < 0:
                p = p + 2 * dy
            else:
                y += sy
                p = p + 2 * (dy - dx)
            x += sx
            points.append((x, y))
            print(k, p, (x, y), sep="\t")
    else:
        while y != y2:
            k += 1
            if p < 0:
                p = p + 2 * dx
            else:
                x += sx
                p = p + 2 * (dx - dy)
            y += sy
            points.append((x, y))
            print(k, p, (x, y), sep="\t")

    return points


def plot_line(pts, x1, y1, x2, y2):
    p_coords = [point[0] for point in pts]
    q_coords = [point[1] for point in pts]

    plt.plot(p_coords, q_coords, marker="o")
    plt.scatter(p_coords, q_coords, color="red")

    plt.title(f"Bresenham Line Drawing ({x1},{y1}) to ({x2},{y2})")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    max_x = max(p_coords + [x1, x2])
    max_y = max(q_coords + [y1, y2])
    min_x = min(p_coords + [x1, x2])
    min_y = min(q_coords + [y1, y2])

    plt.xticks(range(min_x - 1, max_x + 2))
    plt.yticks(range(min_y - 1, max_y + 2))

    plt.grid(True)
    plt.axis("equal")
    plt.show()


# Input coordinates
x1 = int(input("x1: "))
y1 = int(input("y1: "))
x2 = int(input("x2: "))
y2 = int(input("y2: "))

pts = bresenham_line(x1, y1, x2, y2)

p = [point[0] for point in pts]
q = [point[1] for point in pts]

print("P =", p)
print("Q =", q)

plot_line(pts, x1, y1, x2, y2)
