matriz = []
for i in range(4):
    linha = []
    for j in range(4):
        linha.append(int(input()))
    matriz.append(linha)

for j in range(4):
    for i in range(4):
        print(matriz[i][j], end=' ')
    print()
