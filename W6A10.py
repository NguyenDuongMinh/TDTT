lst=list(map(int,input().split()))
k=int(input())
newlst=[]
for i in range (len(lst)):
    start=i
    for j in range(i+1,len(lst)):
        if lst[start]+lst[j]==k:
            newlst.append((lst[start],lst[j]))
a=sorted(newlst, key=lambda x:x[0])
print(list(set(a)))

