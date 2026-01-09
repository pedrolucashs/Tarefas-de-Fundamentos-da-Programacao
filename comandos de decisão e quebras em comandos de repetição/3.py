def funcao(a, b, c, d):
    soma = 0
    if a % 2 == 0:
        soma += a
    if b % 2 == 0:
        soma += b
    if c % 2 == 0:
        soma += c
    if d % 2 == 0:
        soma += d
    return soma

a = int(input('digite um numero: '))
b = int(input('digite um numero: '))
c = int(input('digite um numero: '))
d = int(input('digite um numero: '))
y =funcao(a, b, c, d)
print(y)