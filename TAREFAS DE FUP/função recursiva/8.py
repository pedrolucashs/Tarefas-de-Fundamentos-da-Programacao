def SomaSerie(i, j, k):
    if i > j:
        return 0
    else:
        return SomaSerie(i + k, j, k) + i

