def so_Amstrohg(x):
    b=0
    c=0
    a=x
    y=x
    while x>0:
        b=b+1
        x=x//10
    while a>0:
        d=a%10
        c+=d**b
        a=a//10
    if c==y:
        return True
    return False
x=int(input())
print(so_Amstrohg(x))