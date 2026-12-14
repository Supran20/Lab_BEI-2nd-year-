def simple_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = float(x1)
    y = float(y1)

    points = []
    print(f"{'Step':<6} {'x':<8} {'y':<8} {'Plotted Pixel'}")
    print("-" * 38)

    for k in range(steps + 1):
        px = int(x + 0.5) if x >= 0 else int(x - 0.5)
        py = int(y + 0.5) if y >= 0 else int(y - 0.5)
        points.append((px, py))

        print(f"{k:<6} {x:<8.3f} {y:<8.3f} ({px}, {py})")

        x += x_inc
        y += y_inc

    return points

if __name__ == "__main__":
    x1, y1 = 1, 2
    x2, y2 = 9, 5
    rasterized_points = simple_dda(x1, y1, x2, y2)
    print("\nFinal Rasterized Points:", rasterized_points)