def may_tinh(num1,num2,op):
    if op=="+":
        return round(num1+num2,2)
    elif op=="-":
            return round(num1-num2,2)
    elif op=="*":
            return round(num1*num2,2)
    elif op=="/" and num2!=0:
            return round(num1/num2,2)