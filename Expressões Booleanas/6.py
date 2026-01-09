idade = int(input())
temp_serv = int(input())

if idade >= 65 or temp_serv >= 30 or idade >= 60 and temp_serv >= 25:
    print('Pode se aposentar')
else:
    print('Nao pode se aposentar')