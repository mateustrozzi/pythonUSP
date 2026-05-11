adjacente = 0
x = ''
num = var = 0
while x == '':
    x = input("Digite um número inteiro:\n")
    num = len(x)
    x = int(x)
    if x == 0:
        print("Você optou por sair!")
        break
    else:
        while num != 0:
            num = num - 1
            var = x % 10
            x = x // 10
            if x % 10 == var:
                adjacente += 1
if adjacente > 0:
    print("sim")
else:
    print("não")
            
    
        
