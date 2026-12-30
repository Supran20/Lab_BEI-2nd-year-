# Q2. Draw concentric ellipses with the same center
# but increasing radii.

import matplotlib.pyplot as plt
import numpy as np

def midpoint_ellipse(xc, yc, rx, ry):
    x, y = 0, ry
    A, B = rx**2, ry**2
    points = []

    def plot(x, y, p):
        pixels = [(xc+x, yc+y), (xc-x, yc+y),
                  (xc+x, yc-y), (xc-x, yc-y)]

        points.extend(pixels)

        print(f"{x:<5}{y:<5}{2*B*x:<8}{2*A*y:<8}"
              f"{p:<12.2f}{pixels}")

    # Region 1
    p1 = B - A*ry + 0.25*A

    print("\nREGION 1")
    print("X    Y    2Bx     2Ay     P1          Points")
    print("-"*80)

    while 2*B*x < 2*A*y:
        plot(x, y, p1)
        x += 1

        if p1 < 0:
            p1 += 2*B*x + B
        else:
            y -= 1
            p1 += 2*B*x - 2*A*y + B

    # Region 2
    p2 = B*(x+0.5)**2 + A*(y-1)**2 - A*B

    print("\nREGION 2")
    print("X    Y    2Bx     2Ay     P2          Points")
    print("-"*80)

    while y >= 0:
        plot(x, y, p2)
        y -= 1

        if p2 > 0:
            p2 += A - 2*A*y
        else:
            x += 1
            p2 += 2*B*x - 2*A*y + A

    return list(dict.fromkeys(points))


xc, yc = 0, 0

radii = [(4, 2), (8, 4), (12, 6),
         (16, 8), (20, 10)]

colors = ["blue", "green", "red", "purple", "orange"]

theta = np.linspace(0, 2*np.pi, 500)

for (rx, ry), color in zip(radii, colors):

    print(f"\nELLIPSE: rx = {rx}, ry = {ry}")

    points = midpoint_ellipse(xc, yc, rx, ry)
    X, Y = zip(*points)

    # Actual ellipse
    actual_x = xc + rx*np.cos(theta)
    actual_y = yc + ry*np.sin(theta)

    plt.plot(actual_x, actual_y, "--", color=color)

    # Calculated pixels
    plt.scatter(X, Y, color=color, marker="s",
                s=15, label=f"rx={rx}, ry={ry}")

plt.scatter(xc, yc, color="black", label="Center")

plt.title("Concentric Ellipses")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()