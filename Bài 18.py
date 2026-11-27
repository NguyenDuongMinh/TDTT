n=int(input())
x=0
while 3**x<n:
    x=x+1
if 3**x==n:
    print("n có dạng 3^k")
else:
    print("n không có dạng 3^k")