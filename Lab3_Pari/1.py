
import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    pts = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x = x1
    y = y1

    if dx > dy:
        p = 2 * dy - dx

        for i in range(dx + 1):
            pts.append((x, y))

            if p >= 0:
                y = y + sy
                p = p - 2 * dx

            p = p + 2 * dy
            x = x + sx

    else:
        p = 2 * dx - dy

        for i in range(dy + 1):
            pts.append((x, y))

            if p >= 0:
                x = x + sx
                p = p - 2 * dy

            p = p + 2 * dx
            y = y + sy

    return pts


def plot_line(pts, x1, y1, x2, y2):
    p = [point[0] for point in pts]
    q = [point[1] for point in pts]

    plt.plot(p, q, 'ro-')
    plt.xlabel("X-Axis")
    plt.ylabel("Y-Axis")
    plt.title("Bresenham's Line Drawing Algorithm")
    plt.grid(True)
    plt.show()



x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

pts = bresenham(x1, y1, x2, y2)

plot_line(pts, x1, y1, x2, y2)

p = [point[0] for point in pts]
q = [point[1] for point in pts]

print(f"{'X':<4}{'Y':<5}{'Plot(X,Y)'}")

for x, y in zip(p, q):
    print(f"{x:<4}{y:<5}({x},{y})")
