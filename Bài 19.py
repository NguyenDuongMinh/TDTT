A=int(input())
n=1
c=0
while c<A:
    n=n+1
    a=0
    b=1
    for i in range(n):
        c=a+b
        a=b
        b=c
print(a)