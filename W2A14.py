def compute(a,b,op):
    pheptoan={"+":a+b,"-":a-b,"*":a*b,"/":a/b}
    if op in pheptoan:
        return round(pheptoan[op],2)
