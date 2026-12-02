def quadratic_roots_count(a, b, c):
    if a==0:
        return-c/b
    d=b**2-4*a*c
    if d<0:
        return("vô nghiệm")
    if d==0:
        return -b/2*a
    if d>0:
        return (-b+d**0.5)/(2*a) and (-b-d**0.5)/(2*a)
a,b,c=map(float,input().split())
print(quadratic_roots_count(a, b, c))