#Draw an outline of a chess board using BLD algorithm.

import matplotlib.pyplot as plt


def bresenham_line(x1, y1, x2, y2):
    """Return the pixels on the line from (x1, y1) to (x2, y2)."""
    points = []
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    while True:
        points.append((x1, y1))
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:          # step in x
            err -= dy
            x1 += sx
        if e2 < dx:           # step in y
            err += dx
            y1 += sy
    return points


def chessboard_outline(x0=20, y0=20, square=40, n=8):
    """Return the pixels of an n x n chess board outline."""
    pixels = set()
    size = square * n
    for i in range(n + 1):
        offset = i * square
        # horizontal line
        pixels.update(bresenham_line(x0, y0 + offset, x0 + size, y0 + offset))
        # vertical line
        pixels.update(bresenham_line(x0 + offset, y0, x0 + offset, y0 + size))
    return pixels


def black_squares(x0=20, y0=20, square=40, n=8):
    """Return the pixels of the black squares, filled row by row."""
    pixels = set()
    for row in range(n):
        for col in range(n):
            if (row + col) % 2 == 0:     # a1 (bottom-left) is black
                left = x0 + col * square
                bottom = y0 + row * square
                for y in range(bottom, bottom + square + 1):
                    pixels.update(bresenham_line(left, y, left + square, y))
    return pixels


if __name__ == "__main__":
    pixels = chessboard_outline() | black_squares()

    # One array cell per pixel: 1 = white, 0 = black
    width = max(x for x, _ in pixels) + 21
    height = max(y for _, y in pixels) + 21
    image = [[1] * width for _ in range(height)]
    for x, y in pixels:
        image[y][x] = 0

    plt.figure(figsize=(6, 6))
    plt.imshow(image, cmap="gray", vmin=0, vmax=1,
               origin="lower", interpolation="nearest")
    plt.title("Chess Board using Bresenham's Line Algorithm")
    plt.axis("off")
    plt.savefig("chessboard.png", dpi=150)
    plt.show()