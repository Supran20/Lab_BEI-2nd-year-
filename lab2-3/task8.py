
import turtle
import time

screen = turtle.Screen()
screen.title("Animated BLD Line Drawing")
screen.setup(600, 500)
screen.tracer(0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

def BLD(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    pen.penup()

    while True:
        pen.goto(x1, y1)
        pen.dot(5, "blue")

        screen.update()

        time.sleep(0.05)

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy


# Draw multiple animated lines
BLD(-150, 100, 150, 100)
BLD(-150, 100, 150, -100)
BLD(-150, -100, 150, 100)
BLD(-150, 0, 150, 0)
BLD(0, 150, 0, -150)

turtle.done()
