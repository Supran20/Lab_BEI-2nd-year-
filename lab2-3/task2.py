
import turtle
import time

screen = turtle.Screen()
screen.title("Square using DDA Algorithm")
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

# Square vertices
DDA(-100, 100, 100, 100)
DDA(100, 100, 100, -100)
DDA(100, -100, -100, -100)
DDA(-100, -100, -100, 100)

turtle.done()
