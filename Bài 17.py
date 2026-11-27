n=int(input())
b=0
while n>0:
    a=n%10
    b+=a
    n=n//10
print(b)