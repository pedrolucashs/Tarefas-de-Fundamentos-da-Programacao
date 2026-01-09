maior = None
menor = None

continuar = 1

while continuar:
    numero = int(input())

    if numero < 0:  
        continuar = 0  
    else:
        if maior == None:  
            maior = numero
        if numero > maior:  
            maior = numero
        if menor == None: 
            menor = numero
        if numero < menor:
            menor = numero

if maior != None:
    print(maior)
if menor != None:
    print(menor)