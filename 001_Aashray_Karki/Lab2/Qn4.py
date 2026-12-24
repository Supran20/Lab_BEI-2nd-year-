# Q4. Consider a line (2,4) to (9,4).
# Using simple DDA algorithm, rasterize this line.

import matplotlib.pyplot as plt


x1, y1 = 2, 4
x2, y2 = 9, 4

dx = x2 - x1
dy = y2 - y1

steps = max(abs(dx), abs(dy))

xinc = dx / steps
yinc = dy / steps

x, y = x1, y1
rasterized_points = []

print("Step\tX\tY\tPixel")
for i in range(steps + 1):
    xp = int(x + 0.5)
    yp = int(y + 0.5)

    print(f"{i}\t{x:.3f}\t{y:.3f}\t({xp},{yp})")
    rasterized_points.append((xp, yp))

    x = x + xinc
    y = y + yinc

pixel_x = [point[0] for point in rasterized_points]
pixel_y = [point[1] for point in rasterized_points]
plt.plot(pixel_x, pixel_y, color="red", linewidth=1.5)
plt.plot(pixel_x, pixel_y, 'ks')
plt.xticks(range(11))
plt.yticks(range(11))
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("DDA Line Drawing Algorithm")
plt.axis('equal')
plt.grid()
plt.show()