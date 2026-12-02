def so_hoan_hao(a):
    s=0
    for i in range(1,a):
        if a%i==0:
            s+=i
    if s==a:
        return True
    return False
n=int(input())
print(so_hoan_hao(n))