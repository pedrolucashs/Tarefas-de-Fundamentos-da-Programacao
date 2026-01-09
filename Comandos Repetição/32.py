palavra = str(input())
soma = ''
for i in palavra:
    soma += chr(ord(i) + 1)
print(soma)