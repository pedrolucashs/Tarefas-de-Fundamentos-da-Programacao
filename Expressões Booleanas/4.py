def funcao(n1):
   if n1 % 3 == 0 and n1 % 5 != 0:
        return'True'
   elif n1 % 3 != 0 and n1 % 5 == 0:
        return'True'
   else:
        return 'False'

n1 = int(input())
y = funcao(n1)
print(y)