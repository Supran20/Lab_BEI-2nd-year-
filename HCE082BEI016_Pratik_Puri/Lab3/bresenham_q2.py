import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def plot_line(x1, y1, x2, y2, pixels, title):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_axisbelow(True)

    for px, py in pixels:
        ax.add_patch(
            Rectangle((px - 0.5, py - 0.5), 1, 1,
                      facecolor="lightgray", edgecolor="black",
                      linewidth=0.8)
        )

    ax.plot([x1, x2], [y1, y2], color="black", linestyle="--",
            linewidth=1, label="Ideal line")
    ax.plot([p[0] for p in pixels], [p[1] for p in pixels], "ko",
            markersize=4, label="Pixels")

    xs = [p[0] for p in pixels]
    ys = [p[1] for p in pixels]
    ax.set_xlim(min(xs) - 1.5, max(xs) + 1.5)
    ax.set_ylim(min(ys) - 1.5, max(ys) + 1.5)
    ax.set_xticks(range(min(xs) - 1, max(xs) + 2))
    ax.set_yticks(range(min(ys) - 1, max(ys) + 2))
    ax.set_aspect("equal")
    ax.grid(True, color="gray", linewidth=0.4)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(title)
    ax.legend(loc="best", fontsize=9)

    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output_images")
    os.makedirs(folder, exist_ok=True)
    base = os.path.basename(__file__)
    path = os.path.join(folder, os.path.splitext(base)[0] + "_plot.png")
    fig.savefig(path, dpi=150, bbox_inches="tight")

    if "--no-show" not in sys.argv:
        plt.show()


def bresenham(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1
    steep = dy > dx
    if steep:
        dx, dy = dy, dx

    p = 2 * dy - dx

    print(f"dx = {abs(x2 - x1)}, dy = {abs(y2 - y1)}")
    print(f"Initial decision parameter p0 = {p}")
    print(f"If p < 0 add {2 * dy}, otherwise add {2 * dy - 2 * dx}")
    print()
    print(f"{'k':<5}{'p':<8}{'Pixel (x, y)'}")

    x = x1
    y = y1
    pixels = []
    for k in range(dx + 1):
        pixels.append((x, y))
        shown = p if k < dx else "-"
        print(f"{k:<5}{shown:<8}({x}, {y})")
        if p < 0:
            p += 2 * dy
        else:
            p += 2 * dy - 2 * dx
            if steep:
                x += sx
            else:
                y += sy
        if steep:
            y += sy
        else:
            x += sx

    print()
    print("Digitized pixels:")
    for i in range(0, len(pixels), 5):
        print("  ".join(str(point) for point in pixels[i:i + 5]))

    title = f"Bresenham Line from ({x1}, {y1}) to ({x2}, {y2})"
    plot_line(x1, y1, x2, y2, pixels, title)


bresenham(15, 5, 9, 16)