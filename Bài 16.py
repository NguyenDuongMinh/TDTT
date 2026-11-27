n=int(input())
b=0
c=0
while n>0:
    a=n%10
    if a%2==0:
        b+=1
    else:
        c+=1
    n=n//10
print(b,c)