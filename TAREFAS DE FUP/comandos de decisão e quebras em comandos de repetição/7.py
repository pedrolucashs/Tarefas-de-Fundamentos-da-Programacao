def emprestimo(salario, prestacao):
    porcentagem = salario * 0.20
    return porcentagem

salario = float(input())
prestacao = float(input())

y = emprestimo(salario, prestacao)
if prestacao > y:
    print('Emprestimo nao concedido')
else:
    print('Emprestimo concedido')