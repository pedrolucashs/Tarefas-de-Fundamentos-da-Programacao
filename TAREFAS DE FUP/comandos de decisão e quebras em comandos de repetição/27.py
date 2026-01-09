n = int(input())
menor = float('inf')
maior = float('-inf')

for i in range(n):
    numer = float(input())

    if numer < menor:
        menor = numer

    if numer > maior:
        maior = numer

print(f"{menor:.2f}")
print(f"{maior:.2f}")