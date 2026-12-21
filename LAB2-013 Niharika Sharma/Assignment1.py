#Draw multiple lines in the console using DDA algorithm and form triangle, square, rectangle, pentagon and hexagon. 

import math

WIDTH, HEIGHT = 41, 21

def dda_line(grid, x1, y1, x2, y2):
    """Draw a line on the grid using the DDA algorithm."""
    dx, dy = x2 - x1, y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    x_inc = dx / steps if steps else 0
    y_inc = dy / steps if steps else 0

    x, y = x1, y1
    for _ in range(steps + 1):
        grid[int(y + 0.5)][int(x + 0.5)] = "*"
        x += x_inc
        y += y_inc


def draw_shape(name, corners):
    """Join the corners with DDA lines, closing the shape, and print it."""
    grid = [[" "] * WIDTH for _ in range(HEIGHT)]
    for i, (x1, y1) in enumerate(corners):
        x2, y2 = corners[(i + 1) % len(corners)]
        dda_line(grid, x1, y1, x2, y2)

    print(f"\n{name}\n")
    for row in grid:
        line = "".join(row).rstrip()
        if line:
            print(line)


def regular_polygon(sides, cx=20, cy=10, radius=9):
    """Corners of a regular polygon. x is doubled because
    console characters are about twice as tall as they are wide."""
    corners = []
    for i in range(sides):
        angle = math.radians(-90 + i * 360 / sides)
        x = round(cx + 2 * radius * math.cos(angle))
        y = round(cy + radius * math.sin(angle))
        corners.append((x, y))
    return corners


draw_shape("Triangle", [(20, 0), (38, 16), (2, 16)])
draw_shape("Square", [(8, 2), (32, 2), (32, 14), (8, 14)])
draw_shape("Rectangle", [(2, 4), (38, 4), (38, 14), (2, 14)])
draw_shape("Pentagon", regular_polygon(5))
draw_shape("Hexagon", regular_polygon(6))