def funcao(x):
    if x < 0:
        return 'False' 
    
    raiz = x ** 0.5 
    if raiz % 1 == 0:
        return 'True' 
    else:
        return 'False'