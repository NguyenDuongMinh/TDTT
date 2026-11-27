n=int(input())
def day_so(n):
    a=[]
    while n>1:
        if n%2==0:
            a.append(n)
            n=n//2
        else:
            a.append(n)
            n=3*n+1
    a.append(1)
    return(a)
max=0
x=0
for i in range (1,n+1):
    a=day_so(i)
    if len(a)>max:
        max=len(a)
        x=i
        if len(a)==max:
            continue
print(x,max)