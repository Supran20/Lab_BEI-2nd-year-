"""
Lab 2 - Additional Assignment 2
Draw an 8 x 8 chessboard outline using Bresenham's Line Drawing algorithm.

Run:
    python 3_chessboard_bld.py
"""

import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    """Return all raster points between two endpoints using BLD."""
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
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


def draw_chessboard():
    # An 8 x 8 board has 9 horizontal and 9 vertical boundary/grid lines.
    board_size = 8
    all_points = set()

    # Draw horizontal lines.
    for y in range(board_size + 1):
        all_points.update(bresenham(0, y, board_size, y))

    # Draw vertical lines.
    for x in range(board_size + 1):
        all_points.update(bresenham(x, 0, x, board_size))

    xs = [point[0] for point in all_points]
    ys = [point[1] for point in all_points]

    print("Chessboard boundary and grid pixels generated using BLD.")
    print(f"Total unique plotted grid points: {len(all_points)}")

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.scatter(xs, ys, s=18)
    ax.set_title("8 x 8 Chessboard Grid Using Bresenham Line Algorithm")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_xticks(range(board_size + 1))
    ax.set_yticks(range(board_size + 1))
    ax.grid(True, linewidth=1)
    ax.set_xlim(-0.5, board_size + 0.5)
    ax.set_ylim(-0.5, board_size + 0.5)
    ax.set_aspect("equal", adjustable="box")
    ax.invert_yaxis()
    plt.show()


if __name__ == "__main__":
    draw_chessboard()
