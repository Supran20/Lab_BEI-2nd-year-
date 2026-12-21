"""
Lab 2 - Additional Assignment 3
Animate Bresenham Line Drawing so pixels appear one by one.

Run:
    python 4_animated_bresenham.py
"""

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def bresenham(x1, y1, x2, y2):
    """Return all pixels on the line using Bresenham's algorithm."""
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


def animate_line(x1, y1, x2, y2):
    points = bresenham(x1, y1, x2, y2)

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.set_title("Animated Bresenham Line Drawing")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_xticks(range(min(x1, x2) - 1, max(x1, x2) + 2))
    ax.set_yticks(range(min(y1, y2) - 1, max(y1, y2) + 2))
    ax.grid(True)
    ax.set_xlim(min(x1, x2) - 1, max(x1, x2) + 1)
    ax.set_ylim(min(y1, y2) - 1, max(y1, y2) + 1)
    ax.set_aspect("equal", adjustable="box")

    pixels = ax.scatter([], [], s=100)
    step_text = ax.text(0.02, 0.96, "", transform=ax.transAxes, va="top")

    def update(frame):
        visible = points[:frame + 1]
        xs = [p[0] for p in visible]
        ys = [p[1] for p in visible]
        pixels.set_offsets(list(zip(xs, ys)))
        step_text.set_text(
            f"Pixel {frame + 1}/{len(points)}: {points[frame]}"
        )
        return pixels, step_text

    animation = FuncAnimation(
        fig,
        update,
        frames=len(points),
        interval=350,  # Delay between pixels in milliseconds.
        blit=True,
        repeat=False
    )

    # Keep a reference to the animation until the window is closed.
    plt.show()


if __name__ == "__main__":
    print("Animated Bresenham Line Drawing")
    x1 = int(input("Enter starting x1: "))
    y1 = int(input("Enter starting y1: "))
    x2 = int(input("Enter ending x2: "))
    y2 = int(input("Enter ending y2: "))
    animate_line(x1, y1, x2, y2)
