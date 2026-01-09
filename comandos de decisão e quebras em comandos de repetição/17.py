while 1:
  numer = float(input())
  if numer <= 0:
      print('')
      break
  else:
     quadrado = numer ** 2
     cubo = numer ** 3
     raiz = numer ** (1/2)
     print(f'{quadrado:.2f}')
     print(f'{cubo:.2f}')
     print(f'{raiz:.2f}')