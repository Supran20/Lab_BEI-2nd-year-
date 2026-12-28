import matplotlib.pyplot as plt

def circle(r):
    x, y = 0, r
    p = 1 - r

    print(f"\nRadius = {r}")
    print(f"{'Step':<8}{'X':<8}{'Y':<8}{'P':<8}")
    step = 0

    while x <= y:
        print(f"{step:<8}{x:<8}{y:<8}{p:<8}")

        X = [x, -x, x, -x, y, -y, y, -y]
        Y = [y, y, -y, -y, x, x, -x, -x]

        plt.scatter(X, Y, color="green", marker="s", s=10)

        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*(x-y) + 1

        step += 1

for r in range(5, 26, 5):
    circle(r)

plt.title("Ripple Effect")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis("equal")
plt.grid(True)
plt.show()