continuar = 1
iddj = float("inf")
iddv = float("-inf")
while continuar == 1:
    nome = input()
    idade = int(input())
    
    if idade <= 0:
        continuar = 0
    if idade > 0:
        if idade < iddj:
            nomej = nome
            iddj = idade
        if idade > iddv:
            nomev = nome
            iddv = idade
        
print(nomej)
print(iddj)
print(nomev)
print(iddv)