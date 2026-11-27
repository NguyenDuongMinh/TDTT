import math
n=int(input())
a=[]
for i in range(1,n+1):
    if n%i==0:
        if i==0 or i==1:
            continue
        else:
            for j in range(2,math.isqrt(i)+1):
                if i%j==0:
                    break
            else:
                a.append(i)
print(max(a))

                    