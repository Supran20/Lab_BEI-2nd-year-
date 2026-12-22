def bresenham(start_x, start_y, end_x, end_y):
    delta_x = abs(end_x - start_x)
    delta_y = abs(end_y - start_y)
    step_x = 1 if end_x > start_x else -1
    step_y = 1 if end_y > start_y else -1

    current_x, current_y = start_x, start_y
    points = [(0, None, current_x, current_y)]

    if delta_x > delta_y:
        decision = 2 * delta_y - delta_x
        for count in range(1, delta_x + 1):
            previous_decision = decision
            current_x += step_x
            if decision < 0:
                decision += 2 * delta_y
            else:
                current_y += step_y
                decision += 2 * delta_y - 2 * delta_x
            points.append((count, previous_decision, current_x, current_y))
    else:
        decision = 2 * delta_x - delta_y
        for count in range(1, delta_y + 1):
            previous_decision = decision
            current_y += step_y
            if decision < 0:
                decision += 2 * delta_x
            else:
                current_x += step_x
                decision += 2 * delta_x - 2 * delta_y
            points.append((count, previous_decision, current_x, current_y))

    return points


def show_graph_and_table(points, start_x, start_y, end_x, end_y, output_file=None):
    import matplotlib.pyplot as plt

    x_values = [point[2] for point in points]
    y_values = [point[3] for point in points]

    figure, (graph_area, table_area) = plt.subplots(
        1, 2, figsize=(11, 6), gridspec_kw={"width_ratios": [3, 2]}
    )

    # Graph
    graph_area.plot([start_x, end_x], [start_y, end_y], "r--", linewidth=1, label="Ideal line")
    graph_area.scatter(x_values, y_values, s=60, marker="s", color="blue", label="Plotted pixels")
    graph_area.set_title(f"Bresenham's Line: ({start_x}, {start_y}) to ({end_x}, {end_y})")
    graph_area.set_xlabel("x")
    graph_area.set_ylabel("y")
    graph_area.grid(True)
    graph_area.legend()
    graph_area.set_aspect("equal", adjustable="datalim")

    # Table
    table_area.axis("off")
    table_area.set_title("Plotted points")
    table_data = [
        [count, "-" if decision is None else decision, pixel_x, pixel_y]
        for count, decision, pixel_x, pixel_y in points
    ]
    point_table = table_area.table(
        cellText=table_data,
        colLabels=["Step", "p", "x", "y"],
        loc="center",
        cellLoc="center",
    )
    point_table.auto_set_font_size(False)
    point_table.set_fontsize(10)
    point_table.scale(1, 1.4)

    plt.tight_layout()
    if output_file:
        plt.savefig(output_file)
    else:
        plt.show()


def main():
    try:
        start_x = int(input("Enter x1: "))
        start_y = int(input("Enter y1: "))
        end_x = int(input("Enter x2: "))
        end_y = int(input("Enter y2: "))
    except ValueError:
        print("Please enter whole numbers only.")
        return

    points = bresenham(start_x, start_y, end_x, end_y)

    try:
        show_graph_and_table(points, start_x, start_y, end_x, end_y)
    except ImportError:
        print("matplotlib is not installed. Install it with:  pip install matplotlib")


if __name__ == "__main__":
    main()