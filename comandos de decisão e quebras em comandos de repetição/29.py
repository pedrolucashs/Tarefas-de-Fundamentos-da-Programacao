n = int(input())

divisor = 0

if n == 0:
    print('Nao primo')
elif n == 1:
    print('Nao primo')
else:
    for i in range(1, n + 1):
        if n % i == 0:
            divisor += 1

    if divisor == 2:
        print('Primo')
    else:
        print('Nao primo')
