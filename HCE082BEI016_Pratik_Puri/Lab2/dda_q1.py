import math


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps

    print(f"dx = {dx}, dy = {dy}")
    print(f"steps = {steps}")
    print(f"x_inc = {x_inc}, y_inc = {y_inc}")
    print()
    print(f"{'k':<5}{'x':<10}{'y':<10}{'Pixel (x, y)'}")

    x = float(x1)
    y = float(y1)
    pixels = []
    for k in range(steps + 1):
        px = math.floor(x + 0.5)
        py = math.floor(y + 0.5)
        pixels.append((px, py))
        print(f"{k:<5}{x:<10.3f}{y:<10.3f}({px}, {py})")
        x += x_inc
        y += y_inc

    print()
    print("Rasterized pixels:", pixels)


dda(1, 2, 9, 5)