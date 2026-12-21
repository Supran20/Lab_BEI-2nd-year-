
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x1 = int(input("Enter starting x-coordinate: "))
y1 = int(input("Enter starting y-coordinate: "))
x2 = int(input("Enter ending x-coordinate: "))
y2 = int(input("Enter ending y-coordinate: "))

dx = x2 - x1
dy = y2 - y1

steps = max(abs(dx), abs(dy))

xinc = dx / steps if steps else 0
yinc = dy / steps if steps else 0

x = x1
y = y1

points = []

for i in range(steps + 1):
    points.append((round(x), round(y)))
    x += xinc
    y += yinc

fig, ax = plt.subplots()

ax.set_title("Animated DDA Line Drawing")
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.grid(True)
ax.set_aspect("equal")

ax.set_xlim(min(x1, x2) - 2, max(x1, x2) + 2)
ax.set_ylim(min(y1, y2) - 2, max(y1, y2) + 2)

line, = ax.plot([], [], 'bo-', markersize=6)

def update(frame):
    current = points[:frame + 1]

    x_values = [p[0] for p in current]
    y_values = [p[1] for p in current]

    line.set_data(x_values, y_values)

    return line,

animation = FuncAnimation(
    fig,
    update,
    frames=len(points),
    interval=300,
    repeat=False,
    blit=True
)

plt.show()
