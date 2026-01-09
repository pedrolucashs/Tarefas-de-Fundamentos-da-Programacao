qtd = int(input())

maior = float('-inf') 
ctm = 0

for i in range(qtd):
    numero = int(input())
    
    if numero > maior:
        maior = numero
        ctm = 1
    elif numero == maior:
        ctm += 1

print(f"{maior} \n{ctm}")
