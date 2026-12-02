def tim_he_so(a,b):
    x=1
    y=1
    z=1
    for i in range(1,a+1):
        x*=i
    for k in range(1,b+1):
        y*=k
    if a<b:
        return("Invalid")
    elif a>b:
        for j in range(1,a-b+1):
            z*=j
    else:
        return 1
    return x/(y*z)
a,b=map(int,input().split())
print(tim_he_so(a,b))