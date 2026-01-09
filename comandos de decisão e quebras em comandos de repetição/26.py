maior = float('-inf')
menor = float('inf')
for i in range (10):
    numer = int(input())
    if numer > maior:
        maior = numer
    if numer < menor:
        menor = numer
print (f'{menor:.2f}')
print (f'{maior:.2f}')