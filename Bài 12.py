n=int(input())
S=0
for k in range (1,n):
    if S+k<n:
        S+=k
        i=k 
    else:
        break   
print(i)