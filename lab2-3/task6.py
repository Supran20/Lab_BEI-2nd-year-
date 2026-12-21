
import turtle
import time

screen = turtle.Screen()
screen.title("DDA vs BLD Line Drawing")
screen.setup(900, 600)
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# DDA Algorithm
def DDA(x1, y1, x2, y2, color):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        pen.penup()
        pen.goto(x1, y1)
        pen.dot(5, color)
        screen.update()
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1

    pen.penup()

    for i in range(steps + 1):
        pen.goto(round(x), round(y))
        pen.dot(5, color)
        screen.update()
        time.sleep(0.01)

        x += x_inc
        y += y_inc


# Bresenham Line Drawing Algorithm
def BLD(x1, y1, x2, y2, color):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    pen.penup()

    while True:
        pen.goto(x1, y1)
        pen.dot(5, color)
        screen.update()
        time.sleep(0.01)

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy


# Lines to draw
lines = [
    (-150, 100, 150, 100),
    (-150, 50, 150, 120),
    (-150, 0, 150, 80),
    (-150, -50, 150, 50),
    (-150, -100, 150, -20)
]

# Draw using DDA
pen.goto(-150, 250)
pen.write("DDA ALGORITHM", font=("Arial", 16, "bold"))

for line in lines:
    DDA(*line, "blue")

# Draw using BLD
pen.goto(300, 250)
pen.write("BLD ALGORITHM", font=("Arial", 16, "bold"))

for line in lines:
    x1, y1, x2, y2 = line

    BLD(x1 + 450, y1, x2 + 450, y2, "red")

screen.update()
turtle.done()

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
