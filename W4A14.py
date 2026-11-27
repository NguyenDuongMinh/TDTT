m,n=map(int,input().split())
a=0
if m>n:
    for i in range(1,n+1):
        if m%i==0 and n%i==0:
            if i>a:
                a=i
if m<n:
    for i in range(1,m+1):
        if m%i==0 and n%i==0:
            if i>a:
                a=i
print(a)