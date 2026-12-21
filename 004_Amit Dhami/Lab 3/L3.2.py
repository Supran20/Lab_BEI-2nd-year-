import matplotlib.pyplot as plt

def BLD(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    while True:
        plt.plot(x1, y1, 'ks')

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

def chessboard():
    for i in range(9):
        BLD(i, 0, i, 8)
        BLD(0, i, 8, i)

    plt.title("Chessboard Using BLD Algorithm")
    plt.xlim(-1, 9)
    plt.ylim(-1, 9)
    plt.axis('equal')
    plt.grid(False)
    plt.show()

chessboard()