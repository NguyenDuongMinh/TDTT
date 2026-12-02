import math
def tim_goc(a):
    for i in a:
        b=((a[1][0]-a[0][0])**2+(a[1][1]-a[0][1])**2)**0.5
        c=((a[1][0]-a[2][0])**2+(a[1][1]-a[2][1])**2)**0.5
    d=((a[1][0]-a[0][0])*(a[1][0]-a[2][0]))+((a[1][1]-a[0][1])*(a[1][1]-a[2][1]))
    a=d/(b*c)
    x=math.acos(a)
    y=math.degrees(x)
    return y
a=[(tuple(map(int,input().split()))) for _ in range (3)]
print(tim_goc(a))
