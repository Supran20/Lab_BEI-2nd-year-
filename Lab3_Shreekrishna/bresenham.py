
import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if dx > dy:
        p = 2 * dy - dx

        for _ in range(dx + 1):
            points.append((x, y))

            if p >= 0:
                y += sy
                p -= 2 * dx

            p += 2 * dy
            x += sx

    else:
        p = 2 * dx - dy

        for _ in range(dy + 1):
            points.append((x, y))

            if p >= 0:
                x += sx
                p -= 2 * dy

            p += 2 * dx
            y += sy

    return points


def plot_line(points):
    x_values, y_values = zip(*points)

    plt.figure(figsize=(8, 6))
    plt.plot(x_values, y_values, 'ro-', linewidth=1.5,
             markersize=6, label="Bresenham Line")

    plt.xlabel("X-Axis")
    plt.ylabel("Y-Axis")
    plt.title("Bresenham's Line Drawing Algorithm")

    plt.xticks(range(min(x_values) - 1, max(x_values) + 2))
    plt.yticks(range(min(y_values) - 1, max(y_values) + 2))

    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.axis('equal')
    plt.show()


print("BRESENHAM'S LINE DRAWING ALGORITHM")

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham(x1, y1, x2, y2)

print("\nGenerated Coordinates:")
print(f"{'X':<6}{'Y':<6}{'Plot (X,Y)'}")
print("-" * 25)

for x, y in points:
    print(f"{x:<6}{y:<6}({x}, {y})")


plot_line(points)
