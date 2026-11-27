n=int(input())
b=0
a=abs(n)
while True:
    if a>0:
        b=b+1
        a=a//10

    else:
        break
print(b)