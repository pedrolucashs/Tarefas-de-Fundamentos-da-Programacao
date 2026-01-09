x1 = int(input())
x2 = int(input())

if x1 > x2:
    x1, x2 = x2, x1

soma = 0
produto = 1
conta_impares = 0


for i in range(x1, x2 + 1):
    if i % 2 == 0:
        soma += i
    else:
        produto *= i
        conta_impares += 1  


if conta_impares == 0:
    produto = 1

print(f"{soma}")
print(f"{produto}")
