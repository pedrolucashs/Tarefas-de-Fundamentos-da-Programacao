def somadivisores(n):
    soma = 0  
    for i in range(1, n): 
        if n % i == 0:  
            soma += i  
    return soma  

n = int(input())
y = somadivisores(n)  
print(y)
