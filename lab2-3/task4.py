
import turtle
import time
import math

screen = turtle.Screen()
screen.title("Pentagon using DDA Algorithm")
screen.setup(600, 500)
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

def DDA(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        pen.goto(x1, y1)
        pen.dot(4, "black")
        screen.update()
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1

    for i in range(steps + 1):
        pen.goto(round(x), round(y))
        pen.dot(3, "black")
        screen.update()
        time.sleep(0.01)

        x += x_inc
        y += y_inc

# Generate pentagon vertices
points = []

for i in range(5):
    angle = math.radians(90 + i * 72)

    x = 120 * math.cos(angle)
    y = 120 * math.sin(angle)

    points.append((round(x), round(y)))

# Draw pentagon
for i in range(5):
    x1, y1 = points[i]
    x2, y2 = points[(i + 1) % 5]

    DDA(x1, y1, x2, y2)

turtle.done()
