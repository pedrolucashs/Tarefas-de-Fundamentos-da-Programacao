def funcao(n):
    resultado = 1
    for i in range(2 , n + 1):
        resultado = i ** resultado
    return resultado