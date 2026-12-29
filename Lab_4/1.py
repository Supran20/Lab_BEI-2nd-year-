
import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r
    points = []

    while x <= y:
        symmetric_points = [
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x)
        ]

        for point in symmetric_points:
            if point not in points:
                points.append(point)

        x += 1

        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

    return points


print("MID-POINT CIRCLE DRAWING ALGORITHM")

xc = int(input("Enter center x-coordinate: "))
yc = int(input("Enter center y-coordinate: "))
r = int(input("Enter radius: "))

if r < 0:
    print("Radius must be positive.")
else:
    points = midpoint_circle(xc, yc, r)

    print("\nPlotted Circle Coordinates:")
    print("Step\tX\tY")

    for i, (x, y) in enumerate(points, start=1):
        print(f"{i}\t{x}\t{y}")

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]

    plt.figure(figsize=(7, 7))
    plt.scatter(xs, ys, s=45)

    plt.title("Mid-Point Circle Drawing Algorithm")
    plt.xlabel("X-coordinate")
    plt.ylabel("Y-coordinate")

    margin = r + 2
    plt.xlim(xc - margin, xc + margin)
    plt.ylim(yc - margin, yc + margin)

    plt.xticks(range(xc - margin, xc + margin + 1))
    plt.yticks(range(yc - margin, yc + margin + 1))

    plt.grid(True)
    plt.gca().set_aspect("equal", adjustable="box")
    plt.show()
