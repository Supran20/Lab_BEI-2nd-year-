import matplotlib.pyplot as plt


def bresenham_line(x1, y1, x2, y2):
    """Return the rasterized pixels for a line using Bresenham's algorithm."""
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    step_x = 1 if x1 < x2 else -1
    step_y = 1 if y1 < y2 else -1
    error = dx - dy

    while True:
        points.append((x1, y1))
        if x1 == x2 and y1 == y2:
            break

        doubled_error = 2 * error
        if doubled_error > -dy:
            error -= dy
            x1 += step_x
        if doubled_error < dx:
            error += dx
            y1 += step_y

    return points


def chessboard_outline(size=8):
    """Draw and return the four rasterized edges of an outline-only board."""
    corners = [(0, 0), (size, 0), (size, size), (0, size), (0, 0)]
    pixels = set()

    for start, end in zip(corners, corners[1:]):
        pixels.update(bresenham_line(*start, *end))

    return sorted(pixels)


if __name__ == "__main__":
    board_pixels = chessboard_outline()
    x_pixels, y_pixels = zip(*board_pixels)

    plt.figure(figsize=(6, 6))
    plt.scatter(x_pixels, y_pixels, color="black", marker="s", s=180)
    plt.title("Chessboard Outline using Bresenham Line Drawing")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.xticks(range(9))
    plt.yticks(range(9))
    plt.xlim(-0.5, 8.5)
    plt.ylim(-0.5, 8.5)
    plt.gca().set_aspect("equal")
    plt.grid(True, linestyle=":", linewidth=0.8)
    plt.show()
