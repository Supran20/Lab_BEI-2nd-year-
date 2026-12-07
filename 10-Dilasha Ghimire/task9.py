x1=float(input("Enter x1:"))
x2=float(input("Enter x2:"))
y1=float(input("Enter y1:"))
y2=float(input("Enter y2:"))
p1=(x1,y1)
p2=(x2,y2)
def slope(p1,p2):
    dx=p2[0]-p1[0]
    if dx==0:
        return None
    return (p2[1]-p1[1])/dx
result=slope(p1,p2)
print("Slope:",result)