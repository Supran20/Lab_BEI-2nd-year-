
def bresenham(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    lx = 1 if x2 > x1 else -1   
    ly = 1 if y2 > y1 else -1   

    x, y = x1, y1
    rows = [(0, None, x, y)]    

    if dx > dy:                     
        p = 2 * dy - dx
        for k in range(1, dx + 1):
            used = p
            x += lx
            if p < 0:
                p += 2 * dy
            else:
                y += ly
                p += 2 * dy - 2 * dx
            rows.append((k, used, x, y))
    else:                           
        p = 2 * dx - dy
        for k in range(1, dy + 1):
            used = p
            y += ly
            if p < 0:
                p += 2 * dx
            else:
                x += lx
                p += 2 * dx - 2 * dy
            rows.append((k, used, x, y))

    return rows

def show_graph_and_table(rows, x1, y1, x2, y2, save_path=None):
    import matplotlib.pyplot as plt

    xs = [r[2] for r in rows]
    ys = [r[3] for r in rows]

    fig, (ax_plot, ax_table) = plt.subplots(
        1, 2, figsize=(11, 6), gridspec_kw={"width_ratios": [3, 2]}
    )

    # Graph
    ax_plot.plot([x1, x2], [y1, y2], "r--", linewidth=1, label="Ideal line")
    ax_plot.scatter(xs, ys, s=60, marker="s", color="blue", label="Plotted pixels")
    ax_plot.set_title(f"Bresenham's Line: ({x1}, {y1}) to ({x2}, {y2})")
    ax_plot.set_xlabel("x")
    ax_plot.set_ylabel("y")
    ax_plot.grid(True)
    ax_plot.legend()
    ax_plot.set_aspect("equal", adjustable="datalim")

    # Table
    ax_table.axis("off")
    ax_table.set_title("Plotted points")
    cell_text = [
        [k, "-" if p is None else p, x, y] for k, p, x, y in rows
    ]
    table = ax_table.table(
        cellText=cell_text,
        colLabels=["Step", "p", "x", "y"],
        loc="center",
        cellLoc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.4)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path)
    else:
        plt.show()


def main():
    try:
        x1 = int(input("Enter x1: "))
        y1 = int(input("Enter y1: "))
        x2 = int(input("Enter x2: "))
        y2 = int(input("Enter y2: "))
    except ValueError:
        print("Please enter whole numbers only.")
        return

    rows = bresenham(x1, y1, x2, y2)

    try:
        show_graph_and_table(rows, x1, y1, x2, y2)
    except ImportError:
        print("matplotlib is not installed. Install it with:  pip install matplotlib")


if __name__ == "__main__":
    main()