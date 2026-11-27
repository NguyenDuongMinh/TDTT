n=int(input())
a=list(map(int,input("Nhap n so nguyen:").split()))
b=False
for i in a:
    if i==42:
        b=True
if b:
    print("I've foung the meaning of life")
else:
    print("It's a joke")