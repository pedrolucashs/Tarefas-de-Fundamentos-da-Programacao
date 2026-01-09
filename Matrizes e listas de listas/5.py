matriz = []

for i in range(5):
    linha = []
    for j in range(5):
        linha.append(int(input()))
    matriz.append(linha)

x = int(input())
def funcao(x):
    for i in range(5):
        for j in range(5):
            if matriz[i][j] == x:
                return i, j
    return -1, -1
px, py = funcao(x)
if px != -1:
    print(px)
    print(py)
else:
    print('Nao encontrado')