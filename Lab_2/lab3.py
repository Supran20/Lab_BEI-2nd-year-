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


square_size = 10
board_start = 5
board_end = board_start + 8 * square_size

board_pixels = []

for index in range(9):
    offset = board_start + index * square_size
    # horizontal line
    board_pixels = board_pixels + bresenham(board_start, offset, board_end, offset)
    # vertical line
    board_pixels = board_pixels + bresenham(offset, board_start, offset, board_end)

x_values = [pixel[0] for pixel in board_pixels]
y_values = [pixel[1] for pixel in board_pixels]

plt.figure(figsize=(7, 7))
plt.scatter(x_values, y_values, s=8, marker="s", color="black")
plt.title("Chess board outline using Bresenham's algorithm")
plt.gca().set_aspect("equal")
plt.axis("off")
plt.show()