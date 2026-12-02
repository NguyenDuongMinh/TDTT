def tim_so(a:list,k:int):
    for i in range (len(a)):
        if a[i]==k:
            return i
    return -1