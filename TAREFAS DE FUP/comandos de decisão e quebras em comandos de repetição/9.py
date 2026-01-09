a = int(input())
b = int(input())
c = int(input())

if a < b:
    if a < c:
        menor = a
    else:
        menor = c
else:
    if b < c:
        menor = b
    else:
        menor = c

if a > b:
    if a > c:
        maior = a
    else:
        maior = c
else:
    if b > c:
        maior = b
    else:
        maior = c

if menor == a:
    meio = b if b < c else c
elif menor == b:
    meio = a if a < c else c
else:
    meio = a if a < b else b

print(menor)
print(meio)
print(maior)
