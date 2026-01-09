def invertetudo(frase):
    fraseinv = frase[::-1]
    palavras = fraseinv.split()
    palavrainv = [palavra for palavra in palavras]
    frasefinal = ' '.join(palavrainv)
    return frasefinal
frase = str(input())
y = invertetudo(frase)
print(y)