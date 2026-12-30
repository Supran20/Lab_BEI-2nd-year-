import matplotlib.pyplot as plt 

def midpoint_circle(xc,yc,r):
    x=0
    y=r
    p=5/4-r

    points = []

    while x<=y:
        points.append((xc+x, yc+y))
        points.append((xc-x, yc+y))
        points.append((xc+x, yc-y))
        points.append((xc-x, yc-y))
        points.append((xc+y, yc+x))
        points.append((xc-y, yc+x))
        points.append((xc+y, yc-x))
        points.append((xc-y, yc-x))

        if p<0:
            x += 1
            p += 2*x+1 

        else: 
            x += 1
            y -= 1
            p += 2*x-2*y+1

    return points 

def plot_circle(points, xc, yc, r):
    X = [point[0] for point in points]
    Y = [point[1] for point in points]

    circle=plt.Circle(
        (xc, yc), r, 
        fill=False, 
        color="blue", 
        label='Ideal Circle'
    )

    plt.gca().add_patch(circle)

    plt.scatter(X, Y, color='red', s=5, label='Actual Pixels')
    plt.title("Midpoint Circle Drawing Algorithm")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.axis('equal')
    plt.show()

xc=int(input("Enter xc: "))
yc=int(input("Enter yc: "))
r=int(input("Enter r: "))

pts=midpoint_circle(xc, yc,r)
plot_circle(pts, xc, yc, r)