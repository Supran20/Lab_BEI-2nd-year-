import math
import matplotlib.pyplot as plt

def dda(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1
    points = []

    print(f"dx={dx}, dy={dy}, steps={steps}, x_inc={x_inc}, y_inc={y_inc}")
    print(f"{'k':<4}{'x':<10}{'y':<10}{'plot'}")

    for k in range(steps + 1):

        px = math.floor(x + 0.5)
        py = math.floor(y + 0.5)

        points.append((px, py))

        print(f"{k:<4}{x:<10.3f}{y:<10.3f}({px},{py})")

        x += x_inc
        y += y_inc

    return points


# Taking input from user

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))


# Calling DDA function

points = dda(x1, y1, x2, y2)


# Extracting x and y coordinates

x_points = [p[0] for p in points]
y_points = [p[1] for p in points]


# Drawing the graph

plt.plot(x_points, y_points, marker='o', linestyle='-')

plt.title("DDA Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid(True)
plt.show()