numero = int(input())
unidade1 = numero//100
unidade2 = (numero % 100) // 10
unidade3 = numero % 10
inversaonumero = unidade3 * 100 + unidade2 * 10 + unidade1
print('{}'.format(inversaonumero))