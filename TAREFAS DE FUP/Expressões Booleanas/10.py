def funcao(x1, x2):
    while x2 != 0:
        if x1 == 0 or x2 == 0:
            break
        if x1 > x2:
            x1, x2 = x2, x1 % x2
        else:
            x1, x2 = x1, x2 % x1
    
    return x1
