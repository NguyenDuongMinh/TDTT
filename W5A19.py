def so_ki_dieu(x):
    if x<0:
        return False
    while x>=10:
        tong=0
        while x>0:
            tong+=x%10
            x=x//10
        x=tong
    return x==1

x=int(input())
print(so_ki_dieu(x))