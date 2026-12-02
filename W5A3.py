import math
def so_nguyen_to(n):
    b=0
    nt=True
    if n<2:
        nt=False
    else:
        for i in range(2,math.isqrt(n)+1):
            if n%i==0:
                nt=False
                break
    if nt:
        print(True)
