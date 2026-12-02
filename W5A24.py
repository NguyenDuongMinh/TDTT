import math
def are_collinear(x1,y1,x2,y2,x3,y3):
    a=(y2-y1)/(x2-x1)
    b=y1-a*x1
    if math.isclose(a*x3+b,y3)==True:
        return True
    return False
x1,y1,x2,y2,x3,y3=map(float,input().split())
print(are_collinear(x1,y1,x2,y2,x3,y3))