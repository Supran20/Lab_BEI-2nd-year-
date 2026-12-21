
import matplotlib.pyplot as plt
import math

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    xinc = dx / steps if steps else 0
    yinc = dy / steps if steps else 0

    x, y = x1, y1
    points = []

    for i in range(steps + 1):
        points.append((round(x), round(y)))
        x += xinc
        y += yinc

    return points


def draw_polygon(sides, radius, center_x, center_y, name):
    vertices = []

    for i in range(sides):
        angle = 2 * math.pi * i / sides
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        vertices.append((round(x), round(y)))

    vertices.append(vertices[0])

    all_points = []

    for i in range(sides):
        line = dda_line(
            vertices[i][0], vertices[i][1],
            vertices[i + 1][0], vertices[i + 1][1]
        )
        all_points.extend(line)

    px = [p[0] for p in all_points]
    py = [p[1] for p in all_points]

    plt.plot(px, py, marker='o', label=name)


plt.figure(figsize=(9, 7))

draw_polygon(3, 5, 0, 0, "Triangle")
draw_polygon(4, 5, 15, 0, "Square")
draw_polygon(4, 7, 30, 0, "Rectangle")
draw_polygon(5, 5, 45, 0, "Pentagon")
draw_polygon(6, 5, 60, 0, "Hexagon")

plt.title("Shapes Drawn Using DDA Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()

