def tinh_tong_so(n):
    c=0
    if n<=0:
        return 0
    for x in range (1,n+1):
        b=str(x)
        if len(b)>len(set(b)):
            c+=0
        else:
            c+=x
    return c
n=int(input())
print(tinh_tong_so(n))
