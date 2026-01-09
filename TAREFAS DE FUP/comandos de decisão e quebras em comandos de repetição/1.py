def numeros(n1, n2):
    if n1> n2:
      return n1
    elif n1< n2:
      return n2
    return " Os números são iguais"

print('Vamos identificar qual dos números é maior?')
n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))

y = numeros(n1, n2)
print(f'{y} é o maior número.')
