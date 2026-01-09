def imprimir_matriz(m):
    for i in range(12):
        for j in range(13):
            print(f'{m[i][j]:.2f}', end=' ')
        print()
    print()

def primo(n):
    contador = 0
    for i in range(2, n):
        if n % i == 0:
            contador += 1
    if contador != 0 or n == 0:
        return False
    return True

matriz = []
for i in range(12):
    linha = []
    for j in range(13):
        linha.append(int(input()))
    matriz.append(linha)

matriz_final = []    
for i in range(13):
    maior_primo = float('-inf')
    menor = float('inf')
    linha = []
    for j in range(12):
        valor = matriz[j][i]
        if valor > maior_primo and primo(abs(valor)):
            maior_primo = valor
        if valor < menor:
            menor = valor
    if maior_primo != float('-inf'):
        for j in range(12):
            linha.append(matriz[j][i] / maior_primo)
    else:
        for j in range(12):
            linha.append(matriz[j][i] / menor)
    matriz_final.append(linha)

matriz_transposta = []
for i in range(12):
    linha = []
    for j in range(13):
        linha.append(matriz_final[j][i])
    matriz_transposta.append(linha)

imprimir_matriz(matriz)
imprimir_matriz(matriz_transposta)
