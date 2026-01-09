matriz = []
for i in range(4):
    linha = []
    for j in range(4):
        linha.append(int(input()))
    matriz.append(linha)

soma = 0
for i in range(1, 4):
    for j in range(i):
        soma += matriz[i][j]

print(soma)
