a=tuple(map(int,input().split()))
k=int(input())
b=(a[k:]+a[:k])
print(b)