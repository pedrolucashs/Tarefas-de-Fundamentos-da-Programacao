def funcao(x):
    if x <= 1:
        return 1
    while x % 2 == 0:
        mf = 2
        x //= 2
    f = 3
    while f * f <= x:
        while x % f == 0:
            mf = f
            x //= f
        f += 2
    if x > 2:
        mf = x
    return mf