import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    while True:
        points.append((x1, y1))

        if x1 == x2 and y1 == y2:
            break

        e = 2 * err

        if e > -dy:
            err -= dy
            x1 += sx

        if e < dx:
            err += dx
            y1 += sy

    return points


# Draw chessboard using Bresenham algorithm
for i in range(9):
    # Horizontal lines
    p1 = bresenham(0, i, 8, i)

    # Vertical lines
    p2 = bresenham(i, 0, i, 8)

    x1, y1 = zip(*p1)
    x2, y2 = zip(*p2)

    plt.plot(x1, y1, 'k-')
    plt.plot(x2, y2, 'k-')

plt.title("Chess Board using Bresenham Algorithm")
plt.axis("equal")
plt.axis("off")
plt.show()