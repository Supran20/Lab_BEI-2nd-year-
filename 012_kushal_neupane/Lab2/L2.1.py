
import math
import matplotlib.pyplot as plt

def round_half_up(v):
    # rounding to nearest value
    return int(math.floor(v + 0.5))


def dda(x1, y1, x2, y2):
    # main logic

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        print("Both points are same")
        return [(x1, y1)]

    xinc = dx / steps
    yinc = dy / steps

    print()
    print("dx =", dx, "dy =", dy, "steps =", steps)
    print("xinc =", xinc, "yinc =", yinc)
    print()

    # table header
    print("k", "x", "y", "plot", sep="\t")
    print("-" * 32)

    x, y = x1, y1
    points = []

    for k in range(steps + 1):

        px = round_half_up(x)
        py = round_half_up(y)

        points.append((px, py))

        print(k, round(x, 3), round(y, 3),
              (px, py), sep="\t")

        x = x + xinc
        y = y + yinc

    return points


def plot_line(pts, x1, y1, x2, y2):

    p = [point[0] for point in pts]
    q = [point[1] for point in pts]

    plt.plot(p, q, marker='o')
    plt.scatter(p, q, color='red')

    plt.title("DDA Line Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    plt.xticks(range(0, 11))
    plt.yticks(range(0, 11))

    plt.grid(True)
    plt.axis("equal")
    plt.show()


# Input coordinates

x1 = int(input("x1: "))
y1 = int(input("y1: "))
x2 = int(input("x2: "))
y2 = int(input("y2: "))

pts = dda(x1, y1, x2, y2)

p = [point[0] for point in pts]
q = [point[1] for point in pts]

print("P =", p)
print("Q =", q)

plot_line(pts, x1, y1, x2, y2)
