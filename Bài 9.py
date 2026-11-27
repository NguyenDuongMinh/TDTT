a=int(input())
for i in range (1,a//2+1):
    if i*i==a:
        check=True
        break
if check:
    print("Đây là số chính phương")
else:
    print("Đây không là số chính phương")