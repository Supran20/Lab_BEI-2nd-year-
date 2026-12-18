import os
import struct
import sys
import zlib

import matplotlib.pyplot as plt

SQUARE = 60
MARGIN = 20
SIZE = 8 * SQUARE + 2 * MARGIN

BLACK = 0
WHITE = 255

canvas = [bytearray([WHITE] * SIZE) for _ in range(SIZE)]


def plot(x, y, value):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        canvas[y][x] = value


def bresenham(x1, y1, x2, y2, value):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1
    steep = dy > dx
    if steep:
        dx, dy = dy, dx

    p = 2 * dy - dx
    x = x1
    y = y1
    for _ in range(dx + 1):
        plot(x, y, value)
        if p < 0:
            p += 2 * dy
        else:
            p += 2 * dy - 2 * dx
            if steep:
                x += sx
            else:
                y += sy
        if steep:
            y += sy
        else:
            x += sx


def write_png(path, width, height, rows):
    raw = b"".join(b"\x00" + bytes(row) for row in rows)

    def chunk(tag, data):
        body = tag + data
        length = struct.pack(">I", len(data))
        crc = struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
        return length + body + crc

    header = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", header)
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


for row in range(8):
    for col in range(8):
        if (row + col) % 2 == 1:
            x0 = MARGIN + col * SQUARE
            y0 = MARGIN + row * SQUARE
            for y in range(y0 + 2, y0 + SQUARE):
                bresenham(x0 + 2, y, x0 + SQUARE - 1, y, BLACK)

for i in range(9):
    pos = MARGIN + i * SQUARE
    end = MARGIN + 8 * SQUARE
    for t in range(2):
        bresenham(pos + t, MARGIN, pos + t, end + 1, BLACK)
        bresenham(MARGIN, pos + t, end + 1, pos + t, BLACK)

here = os.path.dirname(os.path.abspath(__file__))
folder = os.path.join(here, "output_images")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "chess_board_output.png")
write_png(path, SIZE, SIZE, canvas)

plot_path = os.path.join(folder, "chess_board_plot.png")
fig, ax = plt.subplots(figsize=(6, 6))
ax.imshow([list(row) for row in canvas], cmap="gray", vmin=0, vmax=255)
ax.set_title("8 x 8 Chess Board using Bresenham's Algorithm")
ax.set_xlabel("x (pixels)")
ax.set_ylabel("y (pixels)")
fig.savefig(plot_path, dpi=150, bbox_inches="tight")

print("8 x 8 chess board drawn using Bresenham's algorithm")
print("Square size:", SQUARE, "pixels")
print("Image size:", SIZE, "x", SIZE, "pixels")
print("Saved as:", os.path.join("output_images", "chess_board_output.png"))
print("Plot saved as:", os.path.join("output_images", "chess_board_plot.png"))

if "--no-show" not in sys.argv:
    plt.show()