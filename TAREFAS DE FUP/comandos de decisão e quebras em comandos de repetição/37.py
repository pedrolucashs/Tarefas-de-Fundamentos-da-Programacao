def simplificar(x, y):
    if y == 0:
        return 
    if x == 0:
        return (0, 1) 
    a, b = x, y
    while b != 0:
        a, b = b, a % b
    divisor = a
    x //= divisor
    y //= divisor
    if y < 0:
        x = -x
        y = -y
    return (x, y)


