def funcao(x):
    num = 1
    for i in range(1 , x + 1):
        for j in range(i):
            print(num , end = ' ')
            num += 1
        print('')
    return ''

x = int(input())
y = funcao(x)
print(y)