import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    points = []
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    error = dx - dy

    while True:
        points.append((x1, y1))
        if x1 == x2 and y1 == y2:
            break

        twice_error = 2 * error
        if twice_error > -dy:
            error -= dy
            x1 += sx
        if twice_error < dx:
            error += dx
            y1 += sy

    return points


plt.figure(figsize=(6, 6))

# Draw all 9 vertical and 9 horizontal lines, making 64 squares
for i in range(9):
    for line in (bresenham(i, 0, i, 8), bresenham(0, i, 8, i)):
        xs, ys = zip(*line)
        plt.plot(xs, ys, color="black", linewidth=1.5)

plt.xlim(-0.5, 8.5)
plt.ylim(-0.5, 8.5)
plt.xticks(range(9))
plt.yticks(range(9))
plt.gca().set_aspect("equal")
plt.grid(False)
plt.title("Chessboard Using Bresenham Line Drawing")
plt.show()