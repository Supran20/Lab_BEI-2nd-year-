import matplotlib.pyplot as plt


def bresenham_line(x1, y1, x2, y2):
    xs, ys = [], []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx + 1):
            xs.append(x)
            ys.append(y)
            x += sx
            if p >= 0:
                y += sy
                p += 2 * dy - 2 * dx
            else:
                p += 2 * dy
    else:
        p = 2 * dx - dy
        for _ in range(dy + 1):
            xs.append(x)
            ys.append(y)
            y += sy
            if p >= 0:
                x += sx
                p += 2 * dx - 2 * dy
            else:
                p += 2 * dx

    return xs, ys


# Draw an 8x8 chessboard outline (9 vertical lines and 9 horizontal lines)
squares = 8
step_size = 10  # 10 units per square -> 0 to 80

plt.figure(figsize=(6, 6))

# Vertical lines
for i in range(squares + 1):
    x = i * step_size
    xs, ys = bresenham_line(x, 0, x, squares * step_size)
    plt.plot(xs, ys, color="black", linewidth=1.5)

# Horizontal lines
for j in range(squares + 1):
    y = j * step_size
    xs, ys = bresenham_line(0, y, squares * step_size, y)
    plt.plot(xs, ys, color="black", linewidth=1.5)

plt.title("Chessboard Outline (Bresenham Line Algorithm)")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.grid(True, linestyle=":", alpha=0.5)
plt.show()