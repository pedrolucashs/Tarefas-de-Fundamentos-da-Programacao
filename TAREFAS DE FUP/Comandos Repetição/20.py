def funcao(x):
    for i in range(x):
        for i in range(i + 1):
            print('*' , end = '')
        print ('')
    for i in range(x):
        for i in range(i + 1 , x):
            print('*' , end = '')
        print ('')
    return print('') 

