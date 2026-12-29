n=list(map(int,input().split()))
lst=[]
for i in range (len(n)):
    a=n[:i+1]
    lst.append(sum(a))
print(lst)