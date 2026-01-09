original = []
for i in range(12):
    linha = []
    for j in range(13):
        linha.append(int(input()))
    original.append(linha)

normalizada = []
for i in range(12):
    max_val = float('-inf')
    linha = []
    for j in range(13):
        if abs(original[i][j]) > max_val:
            max_val = abs(original[i][j])
    for k in range(13):
        linha.append(original[i][k] / max_val)
    normalizada.append(linha)

for i in range(12):
    for j in range(13):
        print(f'{original[i][j]:.2f}', end=' ')
    print()
print()
for i in range(12):
    for j in range(13):
        print(f'{normalizada[i][j]:.2f}', end=' ')
    print()
