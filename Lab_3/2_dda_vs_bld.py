"""
Lab 2 - Additional Assignment 1
Compare DDA and Bresenham Line Drawing (BLD) algorithms.

Run:
    python 2_dda_vs_bld.py
"""

import matplotlib.pyplot as plt


def dda(x1, y1, x2, y2):
    """Return the pixels selected by the Digital Differential Analyzer algorithm."""
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))

    if steps == 0:
        return [(x1, y1)]

    x_increment = dx / steps
    y_increment = dy / steps
    x, y = float(x1), float(y1)
    points = []

    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_increment
        y += y_increment

    return points


def bresenham(x1, y1, x2, y2):
    """Return Bresenham pixels; works in every direction and octant."""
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


def show_comparison(x1, y1, x2, y2):
    dda_points = dda(x1, y1, x2, y2)
    bld_points = bresenham(x1, y1, x2, y2)

    print("\nDDA plotted pixels:")
    print("Step\tX\tY")
    for step, (x, y) in enumerate(dda_points, start=1):
        print(f"{step}\t{x}\t{y}")

    print("\nBresenham plotted pixels:")
    print("Step\tX\tY")
    for step, (x, y) in enumerate(bld_points, start=1):
        print(f"{step}\t{x}\t{y}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    algorithms = [
        (axes[0], dda_points, "DDA Algorithm"),
        (axes[1], bld_points, "Bresenham Line Drawing (BLD)")
    ]

    for ax, points, title in algorithms:
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        ax.plot(xs, ys, linestyle="--", alpha=0.5)
        ax.scatter(xs, ys, s=80)
        for x, y in points:
            ax.annotate(f"({x},{y})", (x, y), xytext=(4, 5),
                        textcoords="offset points", fontsize=8)
        ax.set_title(title)
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_xticks(range(min(x1, x2) - 1, max(x1, x2) + 2))
        ax.set_yticks(range(min(y1, y2) - 1, max(y1, y2) + 2))
        ax.grid(True)
        ax.set_aspect("equal", adjustable="box")

    fig.suptitle("Comparison of DDA and Bresenham Line Algorithms")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("DDA and Bresenham Line Algorithm Comparison")
    x1 = int(input("Enter starting x1: "))
    y1 = int(input("Enter starting y1: "))
    x2 = int(input("Enter ending x2: "))
    y2 = int(input("Enter ending y2: "))
    show_comparison(x1, y1, x2, y2)
