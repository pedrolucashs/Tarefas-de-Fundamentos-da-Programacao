def tabela(x):
    if x == 1:
        return 'Bom Dia - Boa Tarde - Boa Noite'
    elif x == 2:
        return 'Por Favor :) - Com Licenca :D - Muito Obrigado ;)'
    elif x == 3:
        return 'Por Gentileza - Voce poderia - Desculpe'
    elif x == 4:
        return 'Boa Sorte - Tenha Fe'
    else:
        return 'Estudar vale muito a pena!'
        
x = int(input())
y = tabela(x)
print(y)