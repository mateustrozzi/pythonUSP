n = int(input("Digite o valor de n:\n"))
while n < 0:
        print("não existe fatorial de negativos")
        i = n = int(input("Digite o valor de n:\n"))
i = fatorial = 1
while i <= n:
    if n == 0:
        fatorial = 1
        break    
    fatorial *= i
    i += 1
print(fatorial)
            
    
        
