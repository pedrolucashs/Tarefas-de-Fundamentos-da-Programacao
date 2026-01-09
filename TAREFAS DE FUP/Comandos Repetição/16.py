soma = 0
for i in range(50):
    numer = 2 * i + 1
    denomin = 1 + i
    soma += numer / denomin
print('{:.10f}'.format(soma))