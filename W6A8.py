n=list(map(str,input().split()))
dt={}
for i in n:
    dt[i]=dt.get(i,0)+1
print(dt)