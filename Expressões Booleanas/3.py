palavra = input()
letra = input()

vogais = 'aeiouAEIOU'
contador_vogais = 0
nova_palavra = ''

for i in palavra:
    if not i in vogais:
        nova_palavra += i
    else:
        contador_vogais += 1
        nova_palavra += letra

print(contador_vogais)
print(nova_palavra)
