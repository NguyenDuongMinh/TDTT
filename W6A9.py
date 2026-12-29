import ast
dct1=ast.literal_eval(input())
dct2=ast.literal_eval(input())
dct=dct1.copy()
for key in dct2:
    if key in dct:
        dct[key]+=dct2[key]
    else:
        dct[key]=dct2[key]
newdct=dict(sorted(dct.items()))
print(newdct)