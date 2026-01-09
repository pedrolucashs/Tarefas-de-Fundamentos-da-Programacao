soma = 0
validar = 1
for i in range(3):
    nota = float(input())
    if nota < 0:
        print('Nota invalida')
        validar = 0
        break
    elif nota > 10:
        print('Nota invalida')
        validar = 0
        break
    else: 
        soma += nota

media = soma/3
if validar == 1:
    print(f'{media:.2f}')