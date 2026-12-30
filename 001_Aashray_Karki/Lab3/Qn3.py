# Create an animated version where pixels appear
# one by one with a small delay.

import matplotlib.pyplot as plt

x1, y1 = 1, 2
x2, y2 = 9, 5

dx = abs(x2 - x1)
dy = abs(y2 - y1)

sx = 1 if x1 < x2 else -1
sy = 1 if y1 < y2 else -1

p = dx - dy
step = 0

plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xticks(range(11))
plt.yticks(range(11))
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Animated BLD Algorithm")
plt.gca().set_aspect('equal')
plt.grid()

print("Step\tX\tY\tP\tPixel")
print("----------------------------------------")

while True:
    print(f"{step}\t{x1}\t{y1}\t{p}\t({x1},{y1})")

    plt.plot(x1, y1, 'ks', markersize=12)
    plt.pause(0.3)

    if x1 == x2 and y1 == y2:
        break

    e = 2 * p

    if e >= -dy:
        p -= dy
        x1 += sx

    if e <= dx:
        p += dx
        y1 += sy

    step += 1

plt.show()