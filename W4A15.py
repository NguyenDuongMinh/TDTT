m,n=map(int,input().split())
if (4*m-n)//2==int((4*m-n)/2) and (n-2*m)//2==int((n-2*m)//2):
    print((4*m-n)//2, (n-2*m)//2)
else:
    print("Invalid")