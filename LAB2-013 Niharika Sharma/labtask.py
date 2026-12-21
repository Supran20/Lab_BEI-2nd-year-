import math as m 
import matplotlib.pyplot as plt 

def round_half_up(v):
    return int(m.floor(v+0.5))

def dda(x1,y1,x2,y2):
    dx=x2-x1
    dy=y2-y1
    steps=max(abs(dx),abs(dy))
    x_inc = dx/steps 
    y_inc = dy/steps 
    x=x1
    y=y1
    points=[]
    for i in range (steps+1):
        points.append((round_half_up(x),round_half_up(y)))

        x+=x_inc
        y+=y_inc
    return points 

def plot_line(points,x1,y1,x2,y2):
    xs=[p[0] for p in points]
    ys=[p[1] for p in points]

    fig, ax = plt.subplots(figsize=(7,7))
    ax.plot([x1,x2], [y1,y2], "r--", linewidth=1, label="Ideal line")
    ax.scatter(xs, ys, marker="s", s=120, color="royalblue", label="DDA pixels")
    
    #Set the ticks and grid 
    ax.set_xticks(range(min(xs)-1, max(xs)+2))
    ax.set_yticks(range(min(ys)-1, max(ys)+2))
    ax.grid(True)
    ax.set_aspect("equal")
    ax.set_title(f"DDA Line: ({x1},{y1}) to ({x2},{y2})")
    ax.legend()
    plt.show()


x1=int(input("Enter x1: "))
y1=int(input("Enter y1: "))
x2=int(input("Enter x2: "))
y2=int(input("Enter y2: ")) 

pts=dda(x1,y1,x2,y2)
plot_line(pts,x1,y1,x2,y2)