#Create an animated version where pixels appear one by one with a small delay.

import matplotlib.pyplot as plt

def bla_line_animated(x0, y0, x1, y1, delay=0.25):
    """
    Animates Bresenham's Line Algorithm (BLA) across all octants,
    plotting each pixel cell with a delay and printing the error math.
    """
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    min_x, max_x = min(x0, x1) - 1, max(x0, x1) + 2
    min_y, max_y = min(y0, y1) - 1, max(y0, y1) + 2

    plt.ion()
    fig, ax = plt.subplots(figsize=(7.5, 7.5))
    ax.set_xlim(min_x - 0.5, max_x - 0.5)
    ax.set_ylim(min_y - 0.5, max_y - 0.5)
    ax.set_xticks(range(min_x, max_x))
    ax.set_yticks(range(min_y, max_y))
    ax.grid(True, which="both", color="lightgray", linestyle="-", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_title(f"BLA Line Animation: ({x0}, {y0}) -> ({x1}, {y1})")

    # Ideal mathematical line for reference
    ax.plot(
        [x0, x1],
        [y0, y1],
        color="crimson",
        linestyle="--",
        alpha=0.55,
        label="Ideal Line",
    )
    # Mark endpoints
    ax.scatter([x0, x1], [y0, y1], color="black", zorder=5, s=45, label="Endpoints")
    ax.legend(loc="upper left")

    x, y = x0, y0
    step = 0
    pixels = []

    print(f"{'Step':<6} {'Pixel (X, Y)':<15} {'err':<8} {'2*err':<8} {'Move'}")
    print("-" * 56)

    while True:
        e2 = 2 * err
        move_desc = "start" if step == 0 else ""

        # Highlight previous pixel slightly dimmer so the active pixel stands out
        if pixels:
            pixels[-1].set_facecolor("steelblue")
            pixels[-1].set_alpha(0.75)

        cell = plt.Rectangle(
            (x - 0.5, y - 0.5),
            1,
            1,
            facecolor="darkorange",
            edgecolor="white",
            linewidth=1.2,
            alpha=0.92,
            zorder=3,
        )
        ax.add_patch(cell)
        pixels.append(cell)

        label = ax.text(
            x,
            y,
            str(step),
            color="white",
            ha="center",
            va="center",
            fontsize=8,
            fontweight="bold",
            zorder=4,
        )

        print(f"{step:<6} ({x:>2}, {y:>2}){'':<7} {err:<8} {e2:<8} {move_desc}")

        fig.canvas.draw_idle()
        plt.pause(delay)

        if x == x1 and y == y1:
            cell.set_facecolor("seagreen")
            break

        moves = []
        if e2 > -dy:
            err -= dy
            x += sx
            moves.append(f"x{'+' if sx > 0 else '-'}1")
        if e2 < dx:
            err += dx
            y += sy
            moves.append(f"y{'+' if sy > 0 else '-'}1")

        # Update the console row's move column cleanly on the next iteration
        step += 1
        _ = label  # keep reference for clarity

    plt.ioff()
    ax.set_title(
        f"BLA Complete: ({x0}, {y0}) -> ({x1}, {y1}) [{len(pixels)} pixels]"
    )
    plt.show()


if __name__ == "__main__":
    bla_line_animated(2, 1, 12, 8, delay=0.25)
