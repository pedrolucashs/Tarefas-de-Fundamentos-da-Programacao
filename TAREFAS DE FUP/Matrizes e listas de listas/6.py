def ler_matriz():
    mat = []
    for i in range(4):
        lin = []
        for j in range(4):
            elem = int(input())
            lin.append(elem)
        mat.append(lin)
    return mat

def maior_matriz(m1, m2):
    mat_result = []
    for i in range(4):
        lin_result = []
        for j in range(4):
            if m1[i][j] > m2[i][j]:
                lin_result.append(m1[i][j])
            else:
                lin_result.append(m2[i][j])
        mat_result.append(lin_result)
    return mat_result

def imprimir_matriz(mat):
    for lin in mat:
        for elem in lin:
            print(elem, end=' ')
        print()

mat1 = ler_matriz()
mat2 = ler_matriz()
mat_maior = maior_matriz(mat1, mat2)
imprimir_matriz(mat_maior)
