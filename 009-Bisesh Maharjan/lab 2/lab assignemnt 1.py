import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [(x1, y1)]
    x_inc, y_inc = dx / steps, dy / steps
    x, y = x1, y1
    points = []
    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc
    return points

def draw_polygon(vertices, name):
    points = []
    for i in range(len(vertices)):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % len(vertices)]
        points.extend(dda_line(x1, y1, x2, y2))
    xs, ys = zip(*points)
    plt.plot(xs, ys, marker=".", label=name)

if __name__ == "__main__":
    draw_polygon([(1, 5), (4, 9), (7, 5)], "Triangle")
    draw_polygon([(10, 5), (14, 5), (14, 9), (10, 9)], "Square")
    draw_polygon([(17, 5), (23, 5), (23, 9), (17, 9)], "Rectangle")
    draw_polygon([(27, 5), (29, 8), (28, 11), (25, 11), (24, 8)], "Pentagon")
    draw_polygon([(34, 5), (38, 5), (40, 8), (38, 11), (34, 11), (32, 8)], "Hexagon")
    plt.title("Shapes Drawn Using the DDA Algorithm")
    plt.xlabel("X"); plt.ylabel("Y")
    plt.grid(True); plt.axis("equal"); plt.legend()
    plt.show()
