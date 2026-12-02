def point_in_quadrilateral(quad, p):
    a=max(i[0] for i in quad)
    b=max(i[1] for i in quad)
    c=min(i[0] for i in quad)
    d=min(i[1] for i in quad)
    for i in p:
        if c<p[0]<a and d<p[1]<b:
            return True
    return False
quad=[tuple(map(float,input().split())) for _ in range(4)]
p=tuple(map(float,input().split()))
print(point_in_quadrilateral(quad,p))
