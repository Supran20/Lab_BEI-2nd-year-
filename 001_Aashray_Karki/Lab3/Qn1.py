# Draw the same set of lines using DDA and BLD
# algorithms and compare their visual differences.

import matplotlib.pyplot as plt

def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))

    xinc = dx / steps if steps else 0
    yinc = dy / steps if steps else 0

    x, y = x1, y1
    points = []

    for i in range(steps + 1):
        points.append((int(x + 0.5), int(y + 0.5)))
        x += xinc
        y += yinc

    return points


def bld(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    p = dx - dy
    points = []

    while True:
        points.append((x1, y1))

        if x1 == x2 and y1 == y2:
            break

        e = 2 * p

        if e >= -dy:
            p -= dy
            x1 += sx

        if e <= dx:
            p += dx
            y1 += sy

    return points


lines = [(1, 2, 9, 5),
         (2, 1, 5, 9),
         (1, 6, 9, 2),
         (2, 4, 9, 4)]

fig, ax = plt.subplots(2, 4, figsize=(14, 7))

for i, line in enumerate(lines):
    d = dda(*line)
    b = bld(*line)

    print(f"\nLine {i+1}: {line}")
    print("Step\tDDA Pixel\tBLD Pixel")
    print("---------------------------------")

    for j in range(len(d)):
        print(f"{j}\t{d[j]}\t\t{b[j]}")

    ax[0, i].plot(*zip(*d), 'ks')
    ax[1, i].plot(*zip(*b), 'ks')

    ax[0, i].set_title(f"DDA - Line {i+1}")
    ax[1, i].set_title(f"BLD - Line {i+1}")

    for j in range(2):
        ax[j, i].set_xticks(range(11))
        ax[j, i].set_yticks(range(11))
        ax[j, i].set_xlim(0, 10)
        ax[j, i].set_ylim(0, 10)
        ax[j, i].set_aspect('equal')
        ax[j, i].grid()

plt.tight_layout()
plt.show()