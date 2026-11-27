n=int(input())
max = n
min = n
while n != -1:
    if n > max:
        max = n
    if n < min:
        min = n
    n = int(input())
