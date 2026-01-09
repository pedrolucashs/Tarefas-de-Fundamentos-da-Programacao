x1 = int(input())
x2 = int(input())

contador = 0

if x1 > x2:
    maior = x1
    menor = x2
else:
    maior = x2
    menor = x1

while maior >= menor:
    maior -= menor
    contador += 1

print(f"{contador}")
