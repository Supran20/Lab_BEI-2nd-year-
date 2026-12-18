import math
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


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps

    print(f"dx = {dx}, dy = {dy}")
    print(f"steps = {steps}")
    print(f"x_inc = {x_inc}, y_inc = {y_inc}")
    print()
    print(f"{'k':<5}{'x':<10}{'y':<10}{'Pixel (x, y)'}")

    x = float(x1)
    y = float(y1)
    pixels = []
    for k in range(steps + 1):
        px = math.floor(x + 0.5)
        py = math.floor(y + 0.5)
        pixels.append((px, py))
        print(f"{k:<5}{x:<10.3f}{y:<10.3f}({px}, {py})")
        x += x_inc
        y += y_inc

    print()
    print("Rasterized pixels:")
    for i in range(0, len(pixels), 5):
        print("  ".join(str(point) for point in pixels[i:i + 5]))

    title = f"DDA Line from ({x1}, {y1}) to ({x2}, {y2})"
    plot_line(x1, y1, x2, y2, pixels, title)


dda(1, 6, 9, 2)