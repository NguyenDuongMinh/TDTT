import math
a=int(input())
s=1
for i in range(2,math.isqrt(a)+1):
    if a%i==0:
        s+=i
        s+=a//i
    if (math.isqrt(a))**2==a:
        s-=math.isqrt(a)
if s==a:
    print("Đây là số hoàn hảo")
else:
    print("Đây không là số hoàn hảo")