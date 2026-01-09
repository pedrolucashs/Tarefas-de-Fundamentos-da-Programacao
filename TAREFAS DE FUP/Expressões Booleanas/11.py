def funcao(x):
    partes = x.split('/')
    dia = mes = ano = 0
    
    if len(partes) == 3:
        diast, messt, anost = partes
        
        if diast.isnumeric() and messt.isnumeric() and anost.isnumeric() and len(anost) == 4:
            dia = int(diast)
            mes = int(messt)
            ano = int(anost)
            
            if not (1 <= dia <= 31) or not (1 <= mes <= 12):
                dia = mes = ano = 0

    return dia, mes, ano
