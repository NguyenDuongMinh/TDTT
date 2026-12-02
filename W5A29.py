def tim_min_max(a,b,c):
    max_val=a
    min_val=a
    for i in (b,c):
        if i>max_val:
            max_val=i
        if i<min_val:
            min_val=i
    return list[max_val,min_val]
a,b,c=map(float,input().split())
print(tim_min_max(a,b,c))
        