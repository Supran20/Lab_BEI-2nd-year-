
import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    xinc = dx / steps if steps else 0
    yinc = dy / steps if steps else 0

    x, y = x1, y1
    points = []

    for i in range(steps + 1):
        points.append((round(x), round(y)))
        x += xinc
        y += yinc

    return points


plt.figure(figsize=(7, 7))

# Draw horizontal and vertical grid lines
for i in range(9):
    horizontal = dda_line(0, i, 8, i)
    vertical = dda_line(i, 0, i, 8)

    plt.plot(
        [p[0] for p in horizontal],
        [p[1] for p in horizontal],
        color='black'
    )

    plt.plot(
        [p[0] for p in vertical],
        [p[1] for p in vertical],
        color='black'
    )

plt.title("Chessboard Using DDA Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.xticks(range(9))
plt.yticks(range(9))
plt.axis("equal")
plt.grid(False)
plt.show()
