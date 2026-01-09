def funcao(x):
    d, m, a = x.split('/')
    d = int(d)
    if m == '01':
        m = 'janeiro'
    if m == '02':
        m = 'fevereiro'
    if m == '03':
        m = 'marco'
    if m == '04':
        m = 'abril'
    if m == '05':
        m = 'maio'
    if m == '06':
        m = 'junho'
    if m == '07':
        m = 'julho'
    if m == '08':
        m = 'agosto'
    if m == '09':
        m = 'setembro'
    if m == '10':
        m = 'outubro'
    if m == '11':
        m = 'novembro'
    if m == '12':
        m = 'dezembro'
    return(f'{d}' +' de '+ m +' de '+a)