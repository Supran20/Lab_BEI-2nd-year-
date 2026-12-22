import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def midpoint_circle_points(xc, yc, r):
    x, y = 0, r
    p = 1 - r
    xs, ys = [], []

    def add_sym(px, py):
        for sx, sy in [
            (xc + px, yc + py), (xc - px, yc + py),
            (xc + px, yc - py), (xc - px, yc - py),
            (xc + py, yc + px), (xc - py, yc + px),
            (xc + py, yc - px), (xc - py, yc - px),
        ]:
            xs.append(sx)
            ys.append(sy)

    while x <= y:
        add_sym(x, y)
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * x - 2 * y + 1

    return xs, ys


def animate_growing_circle(xc=0, yc=0, min_r=5, max_r=100, step=2):
    radii = list(range(min_r, max_r + 1, step))

    fig, ax = plt.subplots(figsize=(6, 6))
    scatter = ax.scatter([], [], s=12, color="crimson")
    title = ax.set_title("")

    limit = max_r + 15
    ax.set_xlim(xc - limit, xc + limit)
    ax.set_ylim(yc - limit, yc + limit)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, linestyle="--", alpha=0.4)

    def update(frame_idx):
        r = radii[frame_idx]
        xs, ys = midpoint_circle_points(xc, yc, r)
        offsets = list(zip(xs, ys)) if xs else [(xc, yc)]
        scatter.set_offsets(offsets)
        title.set_text(f"Growing Circle Animation — r = {r}")
        return scatter, title

    ani = FuncAnimation(fig, update, frames=len(radii), interval=40, blit=False, repeat=True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    animate_growing_circle(xc=0, yc=0, min_r=5, max_r=90, step=3)