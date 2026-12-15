#Consider a line (1,6) to (9,2). Using simple DDA algorithm rasterize this line.
import math
import matplotlib.pyplot as plt

def rnd(n):
    return int(math.floor(n + 0.5))

def dda(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    if dx == 0 and dy == 0:
        return [(x1, y1)]

    step = max(abs(dx), abs(dy))

    xinc = dx / step
    yinc = dy / step

    x = x1
    y = y1

    for i in range(step + 1):
        points.append((rnd(x), rnd(y)))

        x = x + xinc
        y = y + yinc

    return points


def plot(points):
    x = [i[0] for i in points]
    y = [i[1] for i in points]

    plt.plot(x, y, 'ro-')
    plt.xlabel("X-Axis")
    plt.ylabel("Y-Axis")
    plt.title("DDA Line Drawing Algorithm")
    plt.grid(True)
    plt.show()


x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = dda(x1, y1, x2, y2)

print(f'{"X":<5}{"Y":<5}{"Plot(X,Y)"}')

for x, y in points:
    print(f"{x:<5}{y:<5}({x},{y})")

plot(points)
