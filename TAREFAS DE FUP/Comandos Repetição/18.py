def funcao(x):
    fato = 1
    soma = 0
    for i in range(1, x + 1):
        fato *= i
    for j in str(fato):
        soma+= int(j)
    return soma      