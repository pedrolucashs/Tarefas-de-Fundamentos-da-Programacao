def ler_matriz():
    mat = []
    for i in range(4):
        linha = []
        for j in range(4):
            linha.append(int(input()))
        mat.append(linha)
    return mat

def soma_acima_diagonal(mat):
    soma = 0
    for i in range(4):
        for j in range(i + 1, 4):
            soma += mat[i][j]
    return soma

matriz = ler_matriz()
resultado = soma_acima_diagonal(matriz)
print(resultado)
