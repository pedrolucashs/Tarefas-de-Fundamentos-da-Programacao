def verificacao(x):
    soma = 0
    
    for i in range(1, x):
        if x % i == 0:
            soma += i
    
    if soma == x:
        return "Perfeito"
    else:
        return "Nao perfeito"

x = int(input())
resultado = verificacao(x)
print(resultado)
