
import matplotlib.pyplot as plt

x1 = int(input("Enter starting x-coordinate: "))
y1 = int(input("Enter starting y-coordinate: "))
x2 = int(input("Enter ending x-coordinate: "))
y2 = int(input("Enter ending y-coordinate: "))

dx = x2 - x1
dy = y2 - y1

steps = max(abs(dx), abs(dy))

xinc = dx / steps if steps != 0 else 0
yinc = dy / steps if steps != 0 else 0

x = x1
y = y1

points = []

for i in range(steps + 1):
    points.append((round(x), round(y)))
    x += xinc
    y += yinc

print("\nPlotted Points:")
print("X\tY")

for point in points:
    print(point[0], "\t", point[1])

x_points = [p[0] for p in points]
y_points = [p[1] for p in points]

plt.plot(x_points, y_points, marker='o')
plt.title("DDA Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.show()
