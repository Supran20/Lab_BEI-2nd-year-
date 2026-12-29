
import matplotlib.pyplot as plt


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
n = int(input("Enter number of circles: "))
gap = int(input("Enter radius difference: "))

if n <= 0 or gap <= 0:
    print("Enter positive values.")
else:
    plt.figure(figsize=(7, 7))

    for i in range(1, n + 1):
        r = i * gap
        points = midpoint_circle(xc, yc, r)

        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        plt.scatter(xs, ys, s=12, label=f"Radius {r}")

    plt.title("Concentric Circles - Ripple Effect")
    plt.xlabel("X-coordinate")
    plt.ylabel("Y-coordinate")
    plt.grid(True)
    plt.axis("equal")
    plt.legend()
    plt.show()
