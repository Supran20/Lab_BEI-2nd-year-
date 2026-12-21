
import turtle
import time

screen = turtle.Screen()
screen.title("Chessboard using BLD Algorithm")
screen.setup(600, 600)
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Bresenham Line Drawing Algorithm
def BLD(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    pen.penup()

    while True:
        pen.goto(x1, y1)
        pen.dot(3, "black")
        screen.update()

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

        time.sleep(0.01)


# Chessboard dimensions
x = -160
y = 160
size = 320
cell = 40

# Draw vertical lines
for i in range(9):
    BLD(
        x + i * cell,
        y,
        x + i * cell,
        y - size
    )

# Draw horizontal lines
for i in range(9):
    BLD(
        x,
        y - i * cell,
        x + size,
        y - i * cell
    )

turtle.done()
