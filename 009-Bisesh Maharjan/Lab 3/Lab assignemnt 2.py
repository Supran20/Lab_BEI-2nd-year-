import matplotlib.pyplot as plt

def bld(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    p = dx - dy
    count = 0

    print(f"\nLine from ({x1},{y1}) to ({x2},{y2})")
    print("Step\tX\tY\tP\tPixel")
    print("----------------------------------------")

    while True:
        print(f"{count}\t{x1}\t{y1}\t{p}\t({x1},{y1})")
        plt.plot(x1, y1, 'ks', markersize=6)

        if (x1, y1) == (x2, y2):
            break

        e = 2 * p

        if e >= -dy:
            p = p - dy
            x1 = x1 + sx

        if e <= dx:
            p = p + dx
            y1 = y1 + sy

        count += 1


size = 40
cell_size = 5

for i in range(0, size + 1, cell_size):
    bld(i, 0, i, size)
    bld(0, i, size, i)

plt.title("Chessboard Using Bresenham Line Drawing")
plt.axis('equal')
plt.axis('off')
plt.show()