lst=list(map(int,input().split()))
dct={}
for i in lst:
    dct[i]=dct.get(i,0)+1
new_dct=dict(sorted(dct.items()))
key_max=max(new_dct,key=new_dct.get)
print(key_max)