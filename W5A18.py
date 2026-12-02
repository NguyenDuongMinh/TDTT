def so_doi_xung(x):
    a=0
    c=x
    while x>0:
        b=x%10
        a=a*10+b
        x=x//10
    return a==c
x=int(input())
print(so_doi_xung(x))