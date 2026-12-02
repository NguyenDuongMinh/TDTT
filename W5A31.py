def tong_binh_phuong(n):
    a=0
    for i in range(n+1):
        a+=i**2
    return a
n=int(input())
print(tong_binh_phuong(n))