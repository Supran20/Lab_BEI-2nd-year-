import turtle
import time

def get_circle_points(xc, yc, r):
    """Returns all symmetric points on a circle using the Mid-Point Circle Algorithm."""
    x = 0
    y = r
    p = 1 - r
    points = set()

    def add_8_octants(x_offset, y_offset):
        octants = [
            (xc + x_offset, yc + y_offset),
            (xc + y_offset, yc + x_offset),
            (xc + y_offset, yc - x_offset),
            (xc + x_offset, yc - y_offset),
            (xc - x_offset, yc - y_offset),
            (xc - y_offset, yc - x_offset),
            (xc - y_offset, yc + x_offset),
            (xc - x_offset, yc + y_offset),
        ]
        for pt in octants:
            points.add(pt)

    # Plot initial point (0, r)
    add_8_octants(x, y)

    # Calculate remaining points in the first octant
    while x < y:
        x += 1
        if p < 0:
            p = p + 2 * x + 1
        else:
            y -= 1
            p = p + 2 * (x - y) + 1
        add_8_octants(x, y)

    return points

def animate_growing_circle(xc=0, yc=0, max_radius=25, delay=0.08):
    screen = turtle.Screen()
    screen.title("Growing Circle Animation (Mid-Point Algorithm)")
    screen.bgcolor("white")
    
    # Turn off automatic screen updates for smooth, flicker-free animation
    screen.tracer(0)

    t = turtle.Turtle()
    t.hideturtle()
    t.penup()

    scale = 10  # Pixel spacing multiplier for clear visibility

    try:
        while True:
            for r in range(1, max_radius + 1):
                t.clear()  # Clear previous circle frame

                # Mark center point
                t.goto(xc * scale, yc * scale)
                t.dot(6, "red")

                # Get rasterized coordinates for current radius r
                circle_pixels = get_circle_points(xc, yc, r)

                # Draw all points for the current frame
                for px, py in circle_pixels:
                    t.goto(px * scale, py * scale)
                    t.dot(6, "blue")

                # Display current radius on screen
                t.goto(0, (max_radius + 3) * scale)
                t.color("black")
                t.write(f"Center: ({xc}, {yc})   |   Radius (r): {r}", 
                        align="center", font=("Arial", 12, "bold"))

                screen.update()  # Render the complete frame at once
                time.sleep(delay)

    except turtle.Terminator:
        # Gracefully exit when the user closes the window
        pass

# --- Driver Code ---
if __name__ == "__main__":
    animate_growing_circle(xc=0, yc=0, max_radius=25, delay=0.08)
