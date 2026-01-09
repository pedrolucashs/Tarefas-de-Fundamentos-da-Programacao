x = input()

resultado = ''

cont = 0

for caractere in x:
    cont += 1

for i in range(cont - 1, -1, -1):
    letra = x[i]
    if letra == 'a':
        resultado += '*'
    elif letra == 'A':
        resultado += '*'
    else:
        resultado += letra

print(resultado)
