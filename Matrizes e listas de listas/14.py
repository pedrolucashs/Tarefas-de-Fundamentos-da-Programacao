A = []
B = []
C = []

for i in range(4):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    A.append(linha)

for i in range(4):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    B.append(linha)

for i in range(4):
    linha = []
    for j in range(5):
        linha.append(A[i][j] + B[i][j])
    C.append(linha)

for i in range(4):
    for j in range(5):
        print(C[i][j], end=' ')
    print()
