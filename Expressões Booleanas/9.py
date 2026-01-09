def funcao(x1, x2):
    if x1 > x2:
        maior = x1
    else:
        maior = x2

    for i in range(maior, x1 * x2 + 1, maior):
        if i % x1 == 0 and i % x2 == 0:
            resultado = i
            break
    
    return resultado