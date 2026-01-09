import math
l = int(input())

def funcao(l):
  for i in range(l):
      print((l - i - 1) * '' , end = '')
      for j in range(i + 1):
         print(math.factorial(i) // (math.factorial(j) * math.factorial(i - j)) , end = ' ')
      print()
  return ''

y = funcao(l)
print(y)