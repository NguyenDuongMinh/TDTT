import math
def so(c):
    n=c
    x=[]
    while n>0:
        a=n%10
        x.append(a)
        n=n//10
    if len(x)==len(set(x)):
        print(c)
n=int(input())
b=[]
for i in range(1,n+1):
    if i==0 or i==1:
        continue
    for j in range(2,math.isqrt(i)+1):
        if i%j==0:
            break
    else:
        b.append(i)
for x in b:
    so(x)    