def fator(x1):
    fato = 1
    for i in range(1,  x1 + 1):
        fato *= i 
    return fato
def funcao(x1 , x2):
    return fator(x1) / (fator(x2) * fator(x1 - x2))