import math
import numpy as np
import matplotlib.pyplot as plt

def dda(x1, y1, x2, y2):
    steps = max(abs(x2 - x1), abs(y2 - y1))
    if steps == 0:
        return [(x1, y1)]
    xinc, yinc = (x2 - x1) / steps, (y2 - y1) / steps
    x, y, pixels = x1, y1, []
    for _ in range(steps + 1):
        pixels.append((math.floor(x + 0.5), math.floor(y + 0.5)))
        x += xinc
        y += yinc
    return pixels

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


LINES = [(2, 2, 37, 2),     
         (2, 5, 2, 37),      
         (5, 5, 35, 35),     
         (10, 37, 20, 8),   
         (37, 22, 7, 7)]    

def pixels_of(algorithm, lines):
    return [p for line in lines for p in algorithm(*line)]

def canvas(width, height):
    return np.ones((height, width, 3))

def show(ax, img, title):
    im = ax.imshow(img, origin="lower", interpolation="nearest")
    ax.set_title(title)
    return im

def compare():
    a, b = set(pixels_of(dda, LINES)), set(pixels_of(bresenham, LINES))
    imgs = [canvas(40, 40) for _ in range(3)]
    for x, y in a: imgs[0][y, x] = (0, 0, 1)
    for x, y in b: imgs[1][y, x] = (0, 0.6, 0)
    for x, y in a | b:
        if (x, y) in a and (x, y) in b: color = (0.6, 0.6, 0.6)
        elif (x, y) in a:               color = (0, 0, 1)
        else:                           color = (0, 0.6, 0)
        imgs[2][y, x] = color

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    titles = ["DDA", "Bresenham",
              "Overlay (grey=same, blue=DDA only, green=BLD only)"]
    for ax, img, title in zip(axes, imgs, titles):
        show(ax, img, title)
    fig.tight_layout()
    print("DDA pixels:", len(a), "| BLD pixels:", len(b),
          "| Differing:", len(a ^ b))
    return fig

compare()
plt.show()