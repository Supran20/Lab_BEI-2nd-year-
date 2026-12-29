
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r
    points = set()

    while x <= y:
        points.update([
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x)
        ])

        x += 1

        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

    return points


xc = int(input("Enter center x-coordinate: "))
yc = int(input("Enter center y-coordinate: "))
max_radius = int(input("Enter maximum radius: "))

if max_radius <= 0:
    print("Radius must be positive.")
else:
    fig, ax = plt.subplots(figsize=(7, 7))

    ax.set_title("Growing Circle Animation")
    ax.set_xlabel("X-coordinate")
    ax.set_ylabel("Y-coordinate")

    ax.set_xlim(xc - max_radius - 2, xc + max_radius + 2)
    ax.set_ylim(yc - max_radius - 2, yc + max_radius + 2)
    ax.set_aspect("equal")
    ax.grid(True)

    scatter = ax.scatter([], [], s=25)
    label = ax.text(0.03, 0.95, "", transform=ax.transAxes)

    circles = [
        midpoint_circle(xc, yc, r)
        for r in range(1, max_radius + 1)
    ]

    def update(frame):
        points = list(circles[frame])

        scatter.set_offsets(points)
        label.set_text(f"Radius: {frame + 1}")

        return scatter, label

    animation = FuncAnimation(
        fig,
        update,
        frames=len(circles),
        interval=450,
        blit=True,
        repeat=False
    )

    plt.show()
