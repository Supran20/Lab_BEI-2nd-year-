import matplotlib.pyplot as plt
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))
dx = x2 - x1
dy = y2 - y1
if dx < 0:
    dx = -dx
if dy < 0:
    dy = -dy
x = x1
y = y1
p = 2 * dy - dx
xp = []
yp = []
if dx >= dy:
    for i in range(dx + 1):
        xp.append(x)
        yp.append(y)
        if p < 0:
            p = p + 2 * dy
        else:
            p = p + 2 * dy - 2 * dx
            if y1 < y2:
                y = y + 1
            else:
                y = y - 1
        if x1 < x2:
            x = x + 1
        else:
            x = x - 1
else:
    p = 2 * dx - dy
    for i in range(dy + 1):
        xp.append(x)
        yp.append(y)
        if p < 0:
            p = p + 2 * dx
        else:
            p = p + 2 * dx - 2 * dy
            if x1 < x2:
                x = x + 1
            else:
                x = x - 1
        if y1 < y2:
            y = y + 1
        else:
            y = y - 1
print("Rasterized Points:")
for i in range(dx + 1):
    if i <= dx and i <= dy:
        print(xp[i], yp[i])
plt.plot(xp, yp, 'ro-')
plt.scatter(xp, yp)
plt.title("Bresenham Line Drawing")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid()
plt.show()
