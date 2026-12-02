import math
def is_one_product_of_others(a, b, c):
    if math.isclose(a,b*c)==True or math.isclose(b,c*a)==True or math.isclose(c,b*a)==True:
        return True
    return False
a,b,c=map(float,input().split())
print(is_one_product_of_others(a, b, c))