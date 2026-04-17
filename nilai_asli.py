def n(a,b,c):
    na = a*0.3 + b*0.4 + c*0.3
    if na >= 80:
        h = 'A'
    elif na >= 70:
        h = 'B'
    elif na >= 60:
        h = 'C'
    elif na >= 50:
        h = 'D'
    else:
        h = 'E'
    print("Nilai:", na)
    print("Huruf:", h)
    return na, h
