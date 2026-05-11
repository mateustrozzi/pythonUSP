n = int(input("Digite o valor de n:\n"))
while n <= 0:
        print("erro! número precisa ser positivo e maior que zero")
        n = int(input("Digite o valor de n:\n"))
cont = 0
while cont <= n * 2:
        if cont % 2 != 0:
                print(cont)
        cont += 1

            
    
        
