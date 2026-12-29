dct=input().split()
k=int(input())
new_dct={}
for i in range(1,len(dct),2):
    if int(dct[i])>k:
        new_dct[dct[i-1]]=int(dct[i])
print(new_dct)