def contar(x):
    contador = 0
    for i in x:
        if i == '1':
            contador += 1
    return contador

x = input()
y = contar(x)
print(y)
