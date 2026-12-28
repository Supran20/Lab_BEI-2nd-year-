import matplotlib.pyplot as plt

def circle(r):
    x, y = 0, r
    p = 1 - r
    X, Y = [], []

    print(f"\nRadius = {r}")
    print(f"{'Step':<8}{'X':<8}{'Y':<8}{'P':<8}")
    step = 0

    while x <= y:
        print(f"{step:<8}{x:<8}{y:<8}{p:<8}")

        X.extend([x, -x, x, -x, y, -y, y, -y])
        Y.extend([y, y, -y, -y, x, x, -x, -x])

        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*(x-y) + 1

        step += 1

    return X, Y

for r in range(1, 21):
    plt.clf()
    X, Y = circle(r)

    plt.scatter(X, Y, color="blue", marker="s", s=15)
    plt.title(f"Growing Circle (Radius = {r})")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.axis("equal")
    plt.xlim(-25, 25)
    plt.ylim(-25, 25)
    plt.grid(True)
    plt.pause(0.3)

plt.show()