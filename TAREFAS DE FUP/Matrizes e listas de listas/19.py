import random

n = int(input())
m = int(input())
random.seed(int(input()))
i1 = int(input())
i2 = int(input())

mat = []
for _ in range(n):
    l = []
    for _ in range(m):
        l.append(random.randint(i1, i2))
    mat.append(l)

for l in mat:
    for v in l:
        print(v, end=' ')
    print()

for i in range(n):
    if i % 2 == 0:
        soma = 0
        cont = 0
        for v in mat[i]:
            soma += v
            cont += 1
        media = soma / cont if cont > 0 else 0
        print(f"{media:.2f}")
    else:
        cont = 0
        for v in mat[i]:
            if v % 3 == 0 and v < 0:
                cont += 1
        print(cont)
