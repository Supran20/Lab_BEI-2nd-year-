import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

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


def animate(delay_ms=20):
    pixels = pixels_of(bresenham, chessboard_lines(start=2, cell=5))
    img = canvas(45, 45)
    fig, ax = plt.subplots(figsize=(6, 6))
    im = show(ax, img, "Pixels appearing one by one")

    def update(i):
        x, y = pixels[i]
        img[y, x] = (1, 0, 0)         
        if i > 0:
            px, py = pixels[i - 1]
            img[py, px] = (0, 0, 0)    
        im.set_data(img)
        return [im]

    anim = FuncAnimation(fig, update, frames=len(pixels),
                         interval=delay_ms, repeat=False)
    return fig, anim

fig, anim = animate()  
plt.show()