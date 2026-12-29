n=list(map(int,input().split()))
dct={'positives':0,'negatives':0,'zeros':0}
for i in n:
    if i>0:
        dct['positives']+=1
    elif i<0:
        dct['negatives']+=1
    else:
        dct['zeros']+=1
print(dct)