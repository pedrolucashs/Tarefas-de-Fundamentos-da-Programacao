mat = []

for i in range(20):
    l = []
    for j in range(20):
        l.append(int(input()))
    mat.append(l)

max_val = float('-inf')

for i in range(20):
    for j in range(17):
        prod = mat[j - 1][i] * mat[j][i] * mat[j + 1][i] * mat[j + 2][i]
        if prod > max_val:
            max_val = prod
            x = j - 1
            y = i
            dir = 'baixo'

        prod2 = mat[i][j-1] * mat[i][j] * mat[i][j+1] * mat[i][j+2]
        if prod2 > max_val:
            max_val = prod2
            x = i
            y = j - 1
            dir = 'direita'

for i in range(17):
    for j in range(17):
        prod = mat[i-1][j-1] * mat[i][j] * mat[i+1][j+1] * mat[i+2][j+2]
        if prod > max_val:
            max_val = prod
            x = i - 1
            y = j - 1
            dir = 'direita baixo'

for i in range(17):
    for j in range(3, 20):
        prod = mat[i][j] * mat[i+1][j-1] * mat[i + 2][j - 2] * mat[i + 3][j - 3]
        if prod > max_val:
            max_val = prod
            x = i
            y = j
            dir = 'esquerda baixo'

print(max_val)
print(x)
print(y)
print(dir)
