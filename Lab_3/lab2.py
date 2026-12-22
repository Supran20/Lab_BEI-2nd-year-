import matplotlib.pyplot as plt
def bresenham_line(start_x, start_y, end_x, end_y):
    delta_x = abs(end_x - start_x)
    delta_y = abs(end_y - start_y)
    step_x = 1 if end_x > start_x else -1
    step_y = 1 if end_y > start_y else -1
    current_x, current_y = start_x, start_y
    pixels = [(current_x, current_y)]

    if delta_x >= delta_y:
        decision = 2 * delta_y - delta_x
        for _ in range(delta_x):
            if decision < 0:
                current_x += step_x
                decision += 2 * delta_y
            else:
                current_x += step_x
                current_y += step_y
                decision += 2 * delta_y - 2 * delta_x
            pixels.append((current_x, current_y))
    else:
        decision = 2 * delta_x - delta_y
        for _ in range(delta_y):
            if decision < 0:
                current_y += step_y
                decision += 2 * delta_x
            else:
                current_x += step_x
                current_y += step_y
                decision += 2 * delta_x - 2 * delta_y
            pixels.append((current_x, current_y))
    return pixels

# Draw 8x8 chessboard grid using Bresenham's Line Algorithm
plt.figure(figsize=(6, 6))
grid_size = 8

# Horizontal lines
for row in range(grid_size + 1):
    line_pixels = bresenham_line(0, row, grid_size, row)
    plt.plot([pixel[0] for pixel in line_pixels], [pixel[1] for pixel in line_pixels], color='black', linewidth=1.5)

# Vertical lines
for column in range(grid_size + 1):
    line_pixels = bresenham_line(column, 0, column, grid_size)
    plt.plot([pixel[0] for pixel in line_pixels], [pixel[1] for pixel in line_pixels], color='black', linewidth=1.5)

plt.title("8x8 Chessboard Grid (Bresenham's Line Algorithm)")
plt.xlim(-0.5, grid_size + 0.5)
plt.ylim(-0.5, grid_size + 0.5)
plt.gca().set_aspect('equal', adjustable='box')
plt.xticks(range(grid_size + 1))
plt.yticks(range(grid_size + 1))
plt.show()