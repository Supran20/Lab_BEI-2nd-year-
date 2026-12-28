import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def midpoint_circle_points(xc, yc, r):
    x, y = 0, r
    p = 1.25 - r
    points = []

    while x <= y:
        symmetric_points = [
            (xc+x, yc+y), (xc-x, yc+y),
            (xc+x, yc-y), (xc-x, yc-y),
            (xc+y, yc+x), (xc-y, yc+x),
            (xc+y, yc-x), (xc-y, yc-x)
        ]
        for point in symmetric_points:
            if point not in points:
                points.append(point)

        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*x - 2*y + 1
    return points

xc, yc, radius = 0, 0, 20
points = midpoint_circle_points(xc, yc, radius)

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(xc-radius-2, xc+radius+2)
ax.set_ylim(yc-radius-2, yc+radius+2)
ax.set_aspect("equal")
ax.set_title("Growing Circle Animation")
ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.grid(True)

scatter = ax.scatter([], [], s=25)

def update(frame):
    current = points[:frame+1]
    if current:
        scatter.set_offsets(current)
    return scatter,

animation = FuncAnimation(
    fig, update, frames=len(points),
    interval=80, blit=True, repeat=True
)

plt.show()
