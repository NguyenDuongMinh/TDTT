a,b=map(int,input().split())
def tong_uoc(n):
    S=0
    for i in range (1,n):
        if n%i==0:
            S+=i
    return S
if a>b:
    if tong_uoc(b)==a and tong_uoc(a)==b:
        print("true")
    else:
        print("false")
else:
    if tong_uoc(a)==b and tong_uoc(b)==a:
        print("true")
    else:
        print("false")