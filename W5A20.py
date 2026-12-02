def detect_number_type(s):
    s=s.strip()
    try:
        int(s)
        return('int')
    except ValueError:
        pass
    try:
        float(s)
        return('float')
    except ValueError:
        pass
    return('neither')
x=input()
print(detect_number_type(x))