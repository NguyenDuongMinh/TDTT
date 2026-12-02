def tim_so_khac_khong(b):
    x=0
    for i in range (len(b)):
        if b[i]!=0:
            x+=1
    return x
b=list(map(float,input().split()))
print(tim_so_khac_khong(b))
