import math
def funcao(x, n):
    resultado = 0
    for i in range(n + 1):
        termo = ((-1)**i) * (x**(2*i + 1)) / math.factorial(2*i + 1)
        resultado += termo 
    return resultado

x = float(input())
n = int(input())
y = funcao(x , n)
print('{:.8f}'.format(y))