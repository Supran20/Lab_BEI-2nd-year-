import math
import numpy as np
import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    """Bresenham line drawing (BLD), integer only, all slopes."""
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    sx = 1 if x2 >= x1 else -1
    sy = 1 if y2 >= y1 else -1
    steep = dy > dx
    if steep:
        dx, dy = dy, dx
    p = 2 * dy - dx
    x, y, pixels = x1, y1, []
    for _ in range(dx + 1):
        pixels.append((x, y))
        if p >= 0:                      
            if steep: x += sx
            else:     y += sy
            p -= 2 * dx
        if steep: y += sy             
        else:     x += sx
        p += 2 * dy
    return pixels

def pixels_of(algorithm, lines):
    return [p for line in lines for p in algorithm(*line)]

def canvas(width, height):
    return np.ones((height, width, 3))

def show(ax, img, title):
    im = ax.imshow(img, origin="lower", interpolation="nearest")
    ax.set_title(title)
    return im

def chessboard_lines(start=10, cell=20):
    end = start + 8 * cell
    lines = []
    for i in range(9):
        pos = start + i * cell
        lines.append((start, pos, end, pos))  
        lines.append((pos, start, pos, end))   
    return lines

def chessboard():
    img = canvas(181, 181)
    for x, y in pixels_of(bresenham, chessboard_lines()):
        img[y, x] = (0, 0, 0)
    fig, ax = plt.subplots(figsize=(6, 6))
    show(ax, img, "Chess board outline (Bresenham)")
    return fig

chessboard()
plt.show()