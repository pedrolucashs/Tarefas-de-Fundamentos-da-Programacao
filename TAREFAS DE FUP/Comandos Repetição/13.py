def funcao(x):
    F1 = 1
    F2 = 1
    Fn = 1
    for i in range(x - 2):
        Fn = F1 + F2
        F1 = F2
        F2 = Fn
    return Fn