import math
n=int(input())
b=0
while n>0:
    a=n%10
    if a==0 or a==1:
        b+=0
    else:
        for i in range (2,math.isqrt(a)+1):
            if a%i==0:
                break
        else:
            b+=1
    n=n//10
print(b)