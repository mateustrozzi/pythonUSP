adjacente = not True
x = ''
num = var = 0
while not adjacente:
    x = input("Digite uma sequência númerica que possua dígitos adjacentes, ou zero para encerrar:\n")
    num = len(x)
    x = int(x)
    if x == 0:
        print("Você optou por sair!")
        break
    else:
        while num != 0 and not adjacente:
            num = num - 1
            var = x % 10
            x = x // 10
            if x % 10 == var:
                print("Sequência é adjacente!")
                adjacente = True
            
    
        
