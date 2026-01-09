def operacoes(n1, n2, operacao):
   if operacao == 1:
     media = (n1 + n2) / 2
     return f'{media:.2f}'
   elif operacao == 2:
     if n1>n2:
         dmpm = n1 - n2
         return f'{dmpm:.2f}'
     else:
         dmpm = n2 - n1
         return f'{dmpm:.2f}'
   elif operacao == 3:
     produto = n1 * n2
     return f'{produto:.2f}'
    
   elif operacao == 4:
     if n2 != 0:
         dpps = n1 / n2
         return f'{dpps:.2f}'
     else:
         return 'Erro'
   else:
       return 'Erro'

n1 = float(input())
n2 = float(input())
operacao = int(input())
y = operacoes(n1, n2, operacao)
print(y)