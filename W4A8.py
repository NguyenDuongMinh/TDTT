n=int(input())
b=0
def so_nguoc(n):
    a=0
    b=0
    while n>0:
        b=n%10
        a=a*10+b
        n=n//10
    return a
while str(n)!=str(n)[::-1]:
    n=n+so_nguoc(n)
    b=b+1
print(b,n)