def sum_halves(s):
    x=[]
    if len(s)!=6 or not s.isdigit():
        return False
    for i in s:
        a=int(i)
        x.append(a)
    b=x[0]+x[1]+x[2]
    c=x[3]+x[4]+x[5]
    return b,c
s=input()
print(sum_halves(s))