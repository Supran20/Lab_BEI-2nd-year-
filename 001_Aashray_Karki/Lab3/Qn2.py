# Draw an outline of a chessboard using BLD algorithm.

import matplotlib.pyplot as plt

def bld(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    p = dx - dy
    step = 0

    print(f"\nLine: ({x1},{y1}) to ({x2},{y2})")
    print("Step\tX\tY\tP\tPixel")
    print("----------------------------------------")

    while True:
        print(f"{step}\t{x1}\t{y1}\t{p}\t({x1},{y1})")
        plt.plot(x1, y1, 'ks', markersize=6)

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


size = 40
cell = 5

for i in range(0, size + 1, cell):
    bld(i, 0, i, size)
    bld(0, i, size, i)

plt.title("Chessboard using BLD Algorithm")
plt.axis('equal')
plt.axis('off')
plt.show()