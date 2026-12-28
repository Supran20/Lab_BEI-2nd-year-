import matplotlib.pyplot as plt

def midpoint_circle_points(xc, yc, r):
    x, y = 0, r
    p = 1.25 - r
    points = set()

    while x <= y:
        points.update([
            (xc+x, yc+y), (xc-x, yc+y),
            (xc+x, yc-y), (xc-x, yc-y),
            (xc+y, yc+x), (xc-y, yc+x),
            (xc+y, yc-x), (xc-y, yc-x)
        ])
        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*x - 2*y + 1
    return points

# Ripple/radar effect using concentric midpoint circles
center_x, center_y = 0, 0
radii = [5, 10, 15, 20, 25]

plt.figure(figsize=(7, 7))
for radius in radii:
    points = midpoint_circle_points(center_x, center_y, radius)
    px = [p[0] for p in points]
    py = [p[1] for p in points]
    plt.scatter(px, py, s=12, label=f"Radius {radius}")

plt.title("Concentric Circles - Ripple/Radar Effect")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()
