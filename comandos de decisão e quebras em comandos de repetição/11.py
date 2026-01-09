def operacoes(x1, x2):
    if operacao == '+':
        return x1 + x2
    elif operacao == '-':
        return x1 - x2
    elif operacao == '*':
        return x1 * x2
    elif operacao == '/':
        return x1 / x2
    
x1 = float(input())
operacao = input('')
x2 = float(input())
y = operacoes(x1, x2)
print(f'{y:.2f}')
