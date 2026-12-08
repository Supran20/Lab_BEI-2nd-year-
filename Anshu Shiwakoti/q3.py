x=int(input("enter x cocordinate"))
y=int(input("enter y coordinate"))
if x>0 and y>0:
    print("it lies in the first quadrant")
elif x<0 and y>0:
    print("it lies in second quadrant")
elif x<0 and y<0:
    print("ot lies in 3rd quadrant")
elif x>0 and y<0:
    print("it lies in fourth quadrant")
else:
    if x==0 and y==0:
       print("it lies in the origin")
    elif y==0:
        print("lies in x axis")
    elif x==0:
        print("lies in y axis")