h=int(input())
for i in range (h):
    if i==0:
        print(" "*(h-i-1)+"*")
    elif 1<=i<=h-2:
        print(" "*(h-i-1)+"*"+(2*i-1)*" "+"*")
    elif i==h-1:
        print((2*i+1)*"*")