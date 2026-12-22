import math
import matplotlib.pyplot as plt


def dda(start_x, start_y, end_x, end_y):
    delta_x = end_x - start_x
    delta_y = end_y - start_y

    if abs(delta_x) > abs(delta_y):
        total_steps = abs(delta_x)
    else:
        total_steps = abs(delta_y)

    if total_steps == 0:
        return [(start_x, start_y)]

    increment_x = delta_x / total_steps
    increment_y = delta_y / total_steps

    current_x = start_x
    current_y = start_y
    pixels = []
    for count in range(total_steps + 1):
        # round to the nearest whole number
        pixels.append((math.floor(current_x + 0.5), math.floor(current_y + 0.5)))
        current_x = current_x + increment_x
        current_y = current_y + increment_y
    return pixels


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


test_lines = [
    (0, 0, 36, 30),
    (0, 0, 36, 6),
    (0, 0, 30, 5),
    (0, 0, 36, 10),
    (0, 0, 30, 36),
    (0, 0, 20, 20),
]

figure, (dda_graph, bresenham_graph) = plt.subplots(1, 2, figsize=(12, 6))

dda_total = 0
bresenham_total = 0
mismatch_total = 0

for (start_x, start_y, end_x, end_y) in test_lines:
    dda_pixels = dda(start_x, start_y, end_x, end_y)
    bresenham_pixels = bresenham(start_x, start_y, end_x, end_y)

    dda_total = dda_total + len(dda_pixels)
    bresenham_total = bresenham_total + len(bresenham_pixels)

    for pixel in dda_pixels:
        if pixel not in bresenham_pixels:
            mismatch_total = mismatch_total + 1
            dda_graph.scatter(pixel[0], pixel[1], s=40, marker="s", color="red")

    dda_graph.scatter([pixel[0] for pixel in dda_pixels], [pixel[1] for pixel in dda_pixels],
                      s=15, marker="s", color="blue")
    bresenham_graph.scatter([pixel[0] for pixel in bresenham_pixels], [pixel[1] for pixel in bresenham_pixels],
                            s=15, marker="s", color="green")

dda_graph.set_title("DDA algorithm (red = pixel different from Bresenham)")
bresenham_graph.set_title("Bresenham's algorithm")
for graph in (dda_graph, bresenham_graph):
    graph.grid(True)
    graph.set_aspect("equal")
    graph.set_xlabel("x")
    graph.set_ylabel("y")

figure.suptitle("Pixels plotted: DDA = " + str(dda_total) +
                ", Bresenham = " + str(bresenham_total) +
                ", different pixels = " + str(mismatch_total))
plt.show()