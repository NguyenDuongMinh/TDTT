import math
a,b=map(int,input().split())
S=0
for i in range(a,b+1):
    c=0
    for j in range(1,math.isqrt(i)+1):
        if i%j==0:
            c+=1
    if c==1:
        S+=i
print(S)