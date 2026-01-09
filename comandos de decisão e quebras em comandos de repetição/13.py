import math

def raizes(a, b, c):
    if a == 0:
        return 'Nao eh equacao do 2o grau'

    delta = b**2 - 4*a*c

    if delta < 0:
        return 'Nao existe raiz real'
    elif delta == 0:
        RU = -b / (2 * a)
        return f'{RU:.2f} \nRaiz unica'
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        return f'{x1:.2f} \n{x2:.2f}'

a = float(input())
b = float(input())
c = float(input())
y = raizes(a, b, c)
print(y)