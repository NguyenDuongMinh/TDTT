def is_right_triangle(a,b,c):
    if (a**2+b**2==c**2 or a**2+c**2==b**2 or b**2+c**2==a**2) and a>0 and b>0 and c>0:
        return True
    