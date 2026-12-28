import matplotlib.pyplot as plt

def DDA(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    xinc = dx / steps
    yinc = dy / steps

    x = x1
    y = y1

    for i in range(steps + 1):
        plt.plot(round(x), round(y), 'ks')
        x += xinc
        y += yinc

def chessboard():
    for i in range(9):
        DDA(i, 0, i, 8)
        DDA(0, i, 8, i)

    plt.title("Chessboard Using DDA Algorithm")
    plt.xlim(-1, 9)
    plt.ylim(-1, 9)
    plt.grid(False)
    plt.axis('equal')
    plt.show()

chessboard()