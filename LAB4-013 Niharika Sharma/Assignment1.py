#Simulate a growing circle animation 

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def midpoint_circle(xc, yc, r):
    x=0
    y=r
    p=(5/4)-r

    points=[]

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

def animate_circle(xc, yc, r):
    fig, ax=plt.subplots()

    def update(radius):
        ax.clear()

        points=midpoint_circle(xc, yc, radius)

        X = [point[0] for point in points]
        Y = [point[1] for point in points]

        circle=plt.Circle((xc, yc), radius, fill=False, color='blue')

        ax.add_patch(circle)

        ax.scatter(X, Y, color='red', s=5)

        ax.set_xlim(xc-r-2, xc+r+2)
        ax.set_ylim(yc-r-2, yc+r+2)
        ax.set_aspect('equal')
        ax.set_title("Growing Circle Animation")
        ax.set_xlabel("X-axis")
        ax.set_ylabel("Y-axis")
        ax.grid(True)

    ani= FuncAnimation(
        fig, update, 
        frames=range(1,r+1),
        interval=300, 
        repeat=False
    )

    plt.show()

xc=int(input("Enter xc: "))
yc=int(input("Enter yc: "))
r=int(input("Enter r: "))

animate_circle(xc, yc, r)