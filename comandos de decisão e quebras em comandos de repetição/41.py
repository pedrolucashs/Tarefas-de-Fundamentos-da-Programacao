x = input()

resultado = ''

for i in x:
    if i == '0':
        resultado += '1' 
    else:
        resultado += i
print(resultado)
