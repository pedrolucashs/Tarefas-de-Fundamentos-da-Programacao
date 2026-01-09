def dia(x):
    if x == 1:
        return 'Domingo'
    elif x == 2:
        return 'Segunda-feira'
    elif x == 3:
        return 'Terca-feira'
    elif x == 4:
        return 'Quarta-feira'
    elif x == 5:
        return 'Quinta-feira'
    elif x == 6:
        return 'Sexta-feira'
    elif x == 7:
        return 'Sabado'
    
x = int(input())
y = dia(x)
print(y)