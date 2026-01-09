A = []
B = []
C = []

for i in range(5):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    A.append(linha)

for i in range(5):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    B.append(linha)

for i in range(5):
    linha = []
    for j in range(5):
        soma = 0
        for k in range(5):
            soma += A[i][k] * B[k][j]
        linha.append(soma)
    C.append(linha)

for i in range(5):
    for j in range(5):
        print(C[i][j], end=' ')
    print()

