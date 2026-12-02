def tong_chu_so(n):
    s=0
    while n>0:
        b=n%10
        s+=b
        n=n//10
    return s
a=int(input())
print(tong_chu_so(a))
