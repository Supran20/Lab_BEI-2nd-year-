import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [(x1, y1)]
    x_inc, y_inc = dx / steps, dy / steps
    x, y, points = x1, y1, []
    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc
    return points

def draw_line(points):
    xs, ys = zip(*points)
    plt.plot(xs, ys, "k-")

if __name__ == "__main__":
    start_x, start_y, cell = 0, 0, 40
    for i in range(9):
        draw_line(dda_line(start_x + i*cell, start_y,
                           start_x + i*cell, start_y + 8*cell))
        draw_line(dda_line(start_x, start_y + i*cell,
                           start_x + 8*cell, start_y + i*cell))
    plt.title("Chessboard Grid Using DDA Algorithm")
    plt.axis("equal"); plt.grid(True)
    plt.show()
