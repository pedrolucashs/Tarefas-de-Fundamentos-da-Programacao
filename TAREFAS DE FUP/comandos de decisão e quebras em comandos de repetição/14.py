while True:
    print('1 - Adicao\n2 - Subtracao\n3 - Multiplicacao\n4 - Divisao\n5 - Saida')
    op = int(input())
    if op == 5:
        break
    n1 = float(input())
    n2 = float(input())
    if op == 1:
        print(f'{(n1 + n2):.2f}')
    if op == 2:
        print(f'{(n1-n2):.2f}')
    if op == 3:
        print(f'{(n1 * n2):.2f}')
    if op == 4:
        print(f'{(n1 / n2):.2f}')