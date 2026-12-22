import numpy as np
import matplotlib.pyplot as plt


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


def radar_ripple(xc=0, yc=0, max_radius=100, ring_spacing=15):
    plt.figure(figsize=(7, 7), facecolor="#071318")
    ax = plt.gca()
    ax.set_facecolor("#071318")

    radii = list(range(ring_spacing, max_radius + 1, ring_spacing))
    total = len(radii)

    for i, r in enumerate(radii):
        xs, ys = midpoint_circle_points(xc, yc, r)
        # Outer ripples fade out; inner rings stay brighter
        alpha = max(0.15, 1.0 - (i / total) * 0.8)
        ax.scatter(xs, ys, s=8, color="#00ff88", alpha=alpha)

    # Radar crosshairs
    ax.axhline(yc, color="#00ff88", alpha=0.25, linewidth=1)
    ax.axvline(xc, color="#00ff88", alpha=0.25, linewidth=1)

    # Radar sweep line at 35 degrees
    angle = np.deg2rad(35)
    ax.plot(
        [xc, xc + max_radius * np.cos(angle)],
        [yc, yc + max_radius * np.sin(angle)],
        color="#7dffb3",
        linewidth=2,
        alpha=0.85,
    )

    pad = max_radius * 0.1 + 5
    ax.set_xlim(xc - max_radius - pad, xc + max_radius + pad)
    ax.set_ylim(yc - max_radius - pad, yc + max_radius + pad)
    ax.set_aspect("equal", adjustable="box")
    ax.set_title("Radar / Ripple Effect (Mid-Point Circles)", color="#00ff88")
    ax.tick_params(colors="#00ff88")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    radar_ripple(xc=0, yc=0, max_radius=120, ring_spacing=20)