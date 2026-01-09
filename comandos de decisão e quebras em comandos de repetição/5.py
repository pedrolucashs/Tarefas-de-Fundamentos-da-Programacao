import math
def raiz_quadrada(n):
    if n>0:
      return math.sqrt(n)
    return 'Numero invalido'

n = float(input('Digite um número: '))
resultado = raiz_quadrada(n)
print(f'{resultado:.2f}')