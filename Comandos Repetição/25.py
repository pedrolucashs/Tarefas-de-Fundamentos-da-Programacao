def funcao(n):
    resultado = 0
    for i in range(1 , n + 1):
        nume = i**2 + 1
        deno = i + 3
        serie = nume / deno
        resultado += serie
    return resultado