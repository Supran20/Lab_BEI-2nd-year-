#Create an animated version where pixels appear one by one with a small delay. 

import matplotlib.pyplot as plt
import numpy as np

def dda_line_animated(x0, y0, x1, y1, delay=0.25):
    """
    Animates the Digital Differential Analyzer (DDA) line drawing algorithm.
    
    Parameters:
        x0, y0: Starting coordinates (int)
        x1, y1: Ending coordinates (int)
        delay:  Pause in seconds between plotting each pixel
    """
    dx = x1 - x0
    dy = y1 - y0
    steps = max(abs(dx), abs(dy))

    # Avoid division by zero if start and end points are the same
    if steps == 0:
        x_inc, y_inc = 0, 0
    else:
        x_inc = dx / steps
        y_inc = dy / steps

    # Set up the grid bounds with a small margin
    min_x, max_x = min(x0, x1) - 1, max(x0, x1) + 2
    min_y, max_y = min(y0, y1) - 1, max(y0, y1) + 2

    plt.ion()  # Turn on interactive mode for animation
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_xlim(min_x - 0.5, max_x - 0.5)
    ax.set_ylim(min_y - 0.5, max_y - 0.5)
    ax.set_xticks(range(min_x, max_x))
    ax.set_yticks(range(min_y, max_y))
    ax.grid(True, which="both", color="lightgray", linestyle="-", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_title(f"DDA Line Animation: ({x0}, {y0}) → ({x1}, {y1})")

    # Draw the ideal mathematical line in the background for reference
    ax.plot([x0, x1], [y0, y1], color="red", linestyle="--", alpha=0.5, label="Ideal Line")
    ax.legend(loc="upper left")

    x, y = float(x0), float(y0)
    print(f"{'Step':<6} {'Float X':<10} {'Float Y':<10} {'Pixel (X, Y)'}")
    print("-" * 42)

    for step in range(int(steps) + 1):
        px, py = round(x), round(y)
        print(f"{step:<6} {x:<10.3f} {y:<10.3f} ({px}, {py})")

        # Draw a filled square representing the pixel centered at (px, py)
        pixel = plt.Rectangle(
            (px - 0.5, py - 0.5), 1, 1,
            facecolor="steelblue", edgecolor="white", alpha=0.85
        )
        ax.add_patch(pixel)

        plt.draw()
        plt.pause(delay)

        x += x_inc
        y += y_inc

    plt.ioff()
    ax.set_title(f"DDA Line Complete: ({x0}, {y0}) → ({x1}, {y1}) [{int(steps) + 1} pixels]")
    plt.show()


if __name__ == "__main__":
    # Example: draw a line from (2, 1) to (12, 8)
    dda_line_animated(2, 1, 12, 8, delay=0.25)
