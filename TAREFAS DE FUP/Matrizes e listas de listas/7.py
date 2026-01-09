m = []
for x in range(10):
    l = []
    for y in range(10):
        if x < y:
            l.append(2*x + 7*y - 2)
        elif x == y:
            l.append(3*x**2 - 1)
        else:
            l.append(4*x**3 - 5*y**2 + 1)
    m.append(l)
for linha in m:
    for val in linha:
        print(val, end=' ')
    print()
