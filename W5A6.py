import math
a,b=map(int,input().split())
S=0
for i in range(a,b+1):
    if i==1 or i==0:
        S+=0
    else:
        for j in range (2,math.isqrt(i)+1):
            if i%j==0:
                break
        else:
            S+=i
print(S)