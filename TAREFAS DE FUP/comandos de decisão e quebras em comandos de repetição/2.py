def impar_par(x):
    if x %2 == 0 :
      return 'Par'
    return 'Impar'

x = int(input('Digite um valor: '))
y = impar_par(x)
print(y)

