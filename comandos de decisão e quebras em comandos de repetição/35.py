for i in range(1000, 10000):
    milhar = i // 100 
    unidade = i % 100 
    soma = milhar + unidade
    if soma * soma == i:
        print(i)
