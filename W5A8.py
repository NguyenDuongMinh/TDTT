def khoang_hamming(a,b):
    c=format((a^b),"b")
    d=0
    for x in c:
        if x=="1":
            d+=1
    return(d)
    
a,b=map(int,input().split())
print(khoang_hamming(a,b))