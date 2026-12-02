def dang_cau(a,b):
    if len(a)!=len(b):
        return False
    for i in range (len(a)):
        if a.index(a[i])!=b.index(b[i]):
            return False
    return True