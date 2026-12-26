#Draw an outline of a chess board using DDA algorithm. 

import os

SQ_W, SQ_H = 6, 3                  # size of one square in characters
WHITE = "\033[48;2;255;255;255m "  # one white cell
BLACK = "\033[48;2;0;0;0m "        # one black cell
RESET = "\033[0m"

def dda_line(grid, x1, y1, x2, y2, value):
    """Draw a line on the grid using the DDA algorithm."""
    dx, dy = x2 - x1, y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc, y_inc = dx / steps, dy / steps

    x, y = x1, y1
    for _ in range(steps + 1):
        grid[int(y + 0.5)][int(x + 0.5)] = value
        x += x_inc
        y += y_inc


os.system("")   # enables colours on Windows
grid = [[WHITE] * (8 * SQ_W) for _ in range(8 * SQ_H)]

# Fill the black boxes with horizontal DDA lines
for row in range(8):
    for col in range(8):
        if (row + col) % 2 == 1:
            left, top = col * SQ_W, row * SQ_H
            for y in range(top, top + SQ_H):
                dda_line(grid, left, y, left + SQ_W - 1, y, BLACK)

# A grey border keeps the edge visible on black or white consoles
edge = "\033[48;2;128;128;128m"
print(edge + " " * (8 * SQ_W + 4) + RESET)
for line in grid:
    print(edge + "  " + "".join(line) + edge + "  " + RESET)
print(edge + " " * (8 * SQ_W + 4) + RESET)