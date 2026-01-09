matriz = []
n = int(input())

for i in range(n):
    linha = []
    for  j in range(n):
        linha.append(i*j)
    matriz.append(linha)
    
for i in range(n):
    for j in range(n):
        print(matriz[i][j], end = ' ')
    print()