import matplotlib.pyplot as plt

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = float(x1)
    y = float(y1)

    x_pixels = []
    y_pixels = []

    print(f"{'Step':<6} | {'Exact X':<10} | {'Exact Y':<10} | {'Plotted Pixel'}")
    print("-" * 46)

    for step in range(steps + 1):
        px = round(x)
        py = round(y)
        x_pixels.append(px)
        y_pixels.append(py)

        label = "Start" if step == 0 else str(step)
        print(f"{label:<6} | {x:<10.3f} | {y:<10.3f} | ({px}, {py})")

        x += x_inc
        y += y_inc

    return x_pixels, y_pixels

if __name__ == "__main__":
    x1, y1 = 2, 1
    x2, y2 = 5, 9

    px, py = dda_line(x1, y1, x2, y2)

    plt.figure(figsize=(6, 8))
    plt.plot([x1, x2], [y1, y2], 'r--', label='Ideal Line (2,1) to (5,9)')
    plt.scatter(px, py, color='blue', s=150, marker='s', label='DDA Rasterized Pixels')

    for x_val, y_val in zip(px, py):
        plt.text(x_val + 0.12, y_val, f"({x_val},{y_val})", fontsize=9, va='center')

    plt.title("Simple DDA Line Rasterization: (2,1) to (5,9)")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.xticks(range(0, 8))
    plt.yticks(range(0, 11))
    plt.grid(True, which='both', linestyle=':', linewidth=0.8)
    plt.legend()
    plt.show()