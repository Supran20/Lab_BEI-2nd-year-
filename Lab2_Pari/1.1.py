import math
import matplotlib.pyplot as plt
def round_half_up(v):
    return int(math.floor(v+0.5))
#main logic
def dda(x1,y1,x2,y2):
    pts=[]
    dx=x2-x1
    dy=y2-y1
    if abs(dx)>abs(dy):
        step=abs(dx)
    else:
        step=abs(dy)
    if step==0:
        return [(x1,y1)]
    xinc=dx/step
    yinc=dy/step
 
    x=x1
    y=y1
    for i in range(step+1):
        pts.append((round_half_up(x),round_half_up(y)))
        x=x+xinc
        y=y+yinc
    return pts
 
def plot_line(pts,x1,y1,x2,y2):
    p=[point[0] for point in pts]
    q=[point[1] for point in pts]
    plt.plot(p,q,'ro-')
    plt.xlabel("X-Axis")
    plt.ylabel("Y-Axis")
    plt.title("DDA Line Drawing Algorithm")
    plt.grid(True)
    plt.show() 
 
x1=int(input("Enter x1:"))    
y1=int(input("Enter y1:"))    
x2=int(input("Enter x2:"))    
y2=int(input("Enter y2:"))   
 
pts=dda(x1,y1,x2,y2)
plot_line(pts,x1,y1,x2,y2)
p=[point[0] for point in pts]
q=[point[1] for point in pts]
 
print(f"{'X':<4}{'Y':<5}{'Plot(X,Y)'}")
for x,y in zip(p,q):
    print(f"{x:<4}{y:<5}({x},{y})")