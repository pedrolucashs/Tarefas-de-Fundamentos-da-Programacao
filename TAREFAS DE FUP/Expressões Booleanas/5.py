A = int(input())
B = int(input())
C = int(input())

if A + B > C and A + C > B and B + C > A:
    if A == B == C:
        print('Triangulo equilatero')
    elif A == B or A == C or B == C:
        print('Triangulo isosceles')
    else:
        print('Triangulo escaleno')
else:
    print('Nao triangulo')
