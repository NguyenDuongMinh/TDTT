dct=input().split()
new_dct={}
for i in range(1,len(dct),2):
    new_dct[dct[i]]=dct[i-1]
print(new_dct)