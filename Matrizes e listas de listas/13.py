matriz = []
for i in range(5):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    matriz.append(linha)

soma_colunas = [0] * 5
for j in range(5):
    soma = 0
    for i in range(5):
        soma += matriz[i][j]
    soma_colunas[j] = soma

print(soma_colunas)
