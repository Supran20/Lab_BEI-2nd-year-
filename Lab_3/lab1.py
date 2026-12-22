import matplotlib.pyplot as plt
def bresenham_line(start_x, start_y, end_x, end_y):
    delta_x = abs(end_x - start_x)
    delta_y = abs(end_y - start_y)
    step_x = 1 if end_x > start_x else -1
    step_y = 1 if end_y > start_y else -1
    current_x, current_y = start_x, start_y
    pixels = [(current_x, current_y)]
    if delta_x >= delta_y:
        # Gentle slope (|m| <= 1)
        decision = 2 * delta_y - delta_x
        for _ in range(delta_x):
            if decision < 0:
                current_x = current_x + step_x
                decision = decision + 2 * delta_y
            else:
                current_x = current_x + step_x
                current_y = current_y + step_y
                decision = decision + 2 * delta_y - 2 * delta_x
            pixels.append((current_x, current_y))
    else:
        # Steep slope (|m| > 1)
        decision = 2 * delta_x - delta_y
        for _ in range(delta_y):
            if decision < 0:
                current_y = current_y + step_y
                decision = decision + 2 * delta_x
            else:
                current_x = current_x + step_x
                current_y = current_y + step_y
                decision = decision + 2 * delta_x - 2 * delta_y
            pixels.append((current_x, current_y))

    return pixels

# Asking user for values
start_x = int(input("Enter x1: "))
start_y = int(input("Enter y1: "))
end_x = int(input("Enter x2: "))
end_y = int(input("Enter y2: "))

# Call the function and print result
line_pixels = bresenham_line(start_x, start_y, end_x, end_y)
print("Plotted Points:", line_pixels)

# Plot the line visually using matplotlib
x_values = [pixel[0] for pixel in line_pixels]
y_values = [pixel[1] for pixel in line_pixels]

plt.plot(x_values, y_values, marker='o', color='blue')
plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()