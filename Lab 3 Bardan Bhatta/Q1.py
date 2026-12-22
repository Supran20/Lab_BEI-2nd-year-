import matplotlib.pyplot as plt


def plot_eight_way_symmetry(xc, yc, x, y, xs, ys):
    points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x),
    ]
    for px, py in points:
        xs.append(px)
        ys.append(py)
    return points


def midpoint_circle(xc, yc, r, show_table=True, draw=True):
    x = 0
    y = r
    p = 1 - r
    step = 0

    xs, ys = [], []

    if show_table:
        print(f"\nMid-Point Circle Table (Center=({xc},{yc}), Radius={r})")
        print("-" * 92)
        print(f"{'Step':<5} {'p_k':<6} {'(x, y)':<10} {'8-Way Symmetric Points (x, y)'}")
        print("-" * 92)

    while x <= y:
        sym_pts = plot_eight_way_symmetry(xc, yc, x, y, xs, ys)

        if show_table:
            pts_str = ", ".join(f"({px},{py})" for px, py in sym_pts)
            print(f"{step:<5} {p:<6} ({x},{y}){'':<4} {pts_str}")

        step += 1
        x += 1
        if p < 0:
            p = p + 2 * x + 1
        else:
            y -= 1
            p = p + 2 * x - 2 * y + 1

    if show_table:
        print("-" * 92)

    return xs, ys


if __name__ == "__main__":
    xc = int(input("Enter center x (xc): "))
    yc = int(input("Enter center y (yc): "))
    r = int(input("Enter radius (r): "))

    xs, ys = midpoint_circle(xc, yc, r, show_table=True)

    plt.figure(figsize=(6, 6))
    plt.scatter(xs, ys, s=18, color="royalblue")
    plt.gca().set_aspect("equal", adjustable="box")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.title(f"Mid-Point Circle: Center=({xc}, {yc}), r={r}")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()