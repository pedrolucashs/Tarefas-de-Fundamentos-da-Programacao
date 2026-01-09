def funcao(x):
    fator = 1
    soma = 1
    for i in range(1,  x + 1):
        fator *= i 
        soma += (1 / fator)
    return soma