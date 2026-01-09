texto = input()
resultado = ''
vogais = 'aeiouAEIOU'

for letra in texto:
    if letra not in vogais:
        resultado += letra

print(resultado)
