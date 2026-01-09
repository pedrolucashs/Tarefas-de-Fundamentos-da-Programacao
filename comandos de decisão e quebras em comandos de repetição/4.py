def maior_numero(a, b, c):
    if a>=b>=c:
      return a
    if a>=c>=b:
      return a
    if b>=a>=c:
      return b
    if b>=c>=a:
      return b
    if c>=a>=b:
      return c
    if c>=b>=a:
      return c
    
a = float(input('Digite um valor: '))
b = float(input('Digite outro valor: '))
c = float(input('Digite o último valor: '))

y = maior_numero(a, b, c)
print(y)