
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    error = dx - dy
    points = []
    step = 0

    print("\nStep\tX\tY\tDecision Error")
    print("--------------------------------")

    while True:
        points.append((x1, y1))
        print(f"{step}\t{x1}\t{y1}\t{error}")

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * error

        if e2 > -dy:
            error -= dy
            x1 += sx

        if e2 < dx:
            error += dx
            y1 += sy

        step += 1

    return points


# Input endpoints
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham_line(x1, y1, x2, y2)

# Extract coordinates
x_values = [p[0] for p in points]
y_values = [p[1] for p in points]

# Graphical representation
plt.figure(figsize=(8, 6))
plt.plot(x_values, y_values, color='green', linewidth=1)
plt.scatter(x_values, y_values, color='red', s=80)

for x, y in points:
    plt.text(x + 0.1, y + 0.1, f"({x},{y})")

plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.xticks(range(min(x_values)-1, max(x_values)+2))
plt.yticks(range(min(y_values)-1, max(y_values)+2))
plt.gca().set_aspect('equal', adjustable='box')
plt.show()
