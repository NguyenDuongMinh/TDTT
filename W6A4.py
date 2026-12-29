n=input().split()
dct={}
for i in n:
    key,value=i.split(':')
    dct.setdefault(key,[]).append(value)
print(dct)