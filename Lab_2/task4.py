import matplotlib.pyplot as plt
def bresenham(start_x, start_y, end_x, end_y):
    delta_x = abs(end_x - start_x)
    delta_y = abs(end_y - start_y)

    if end_x > start_x:
        step_x = 1
    else:
        step_x = -1
    if end_y > start_y:
        step_y = 1
    else:
        step_y = -1

    current_x = start_x
    current_y = start_y
    pixels = [(current_x, current_y)]

    if delta_x > delta_y:
        decision = 2 * delta_y - delta_x
        for count in range(delta_x):
            current_x = current_x + step_x
            if decision < 0:
                decision = decision + 2 * delta_y
            else:
                current_y = current_y + step_y
                decision = decision + 2 * delta_y - 2 * delta_x
            pixels.append((current_x, current_y))
    else:
        decision = 2 * delta_x - delta_y
        for count in range(delta_y):
            current_y = current_y + step_y
            if decision < 0:
                decision = decision + 2 * delta_x
            else:
                current_x = current_x + step_x
                decision = decision + 2 * delta_x - 2 * delta_y
            pixels.append((current_x, current_y))
    return pixels


start_x = int(input("Enter x1: "))
start_y = int(input("Enter y1: "))
end_x = int(input("Enter x2: "))
end_y = int(input("Enter y2: "))

line_pixels = bresenham(start_x, start_y, end_x, end_y)

plt.figure(figsize=(7, 6))
plt.xlim(min(start_x, end_x) - 1, max(start_x, end_x) + 1)
plt.ylim(min(start_y, end_y) - 1, max(start_y, end_y) + 1)
plt.grid(True)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Bresenham's line (animated)")

for (pixel_x, pixel_y) in line_pixels:
    plt.scatter(pixel_x, pixel_y, s=60, marker="s", color="blue")
    plt.title("Plotting pixel (" + str(pixel_x) + ", " + str(pixel_y) + ")")
    plt.pause(0.3)

plt.title("Done! Total pixels: " + str(len(line_pixels)))
plt.show()