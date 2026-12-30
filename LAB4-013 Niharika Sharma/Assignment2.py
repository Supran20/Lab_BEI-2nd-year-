#Create a ripple or radar effect by drawing multiple concentric circles. 

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def ripple_effect(xc,yc,max_radius):
    fig, ax=plt.subplots()

    def update(frame):
        ax.clear()

        for r in range(1,max_radius+1):
            radius=(r+frame) % max_radius

            if radius==0:
                radius=max_radius

            circle=plt.Circle((xc,yc), radius, fill=False, color='blue')

            ax.add_patch(circle)

        ax.scatter(xc, yc, color='red', s=20)

        ax.set_xlim(xc-max_radius-1, xc+max_radius+1)
        ax.set_ylim(yc-max_radius-1, yc+max_radius+1)
        ax.set_aspect('equal')
        ax.set_title("Radar Effect")
        ax.set_xlabel("X-axis")
        ax.set_ylabel("Y-axis")
        ax.grid(True)

    ani=FuncAnimation(fig, update, frames=range(100), interval=100, repeat=True)

    plt.show()

xc=int(input("Enter xc: "))
yc=int(input("Enter yc: "))
max_radius=int(input("Enter maximum radius: "))

ripple_effect(xc,yc,max_radius)