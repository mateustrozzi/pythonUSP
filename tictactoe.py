def desenha():
    print('\n\n')
    print('    |    |')
    for i in range(1,13):
        print('_',end='')
        if i % 4 == 0 and i > 2 and i < 12:
            print(end='|')
            if i > 8:
                break
    print('\n    |    |')
    print('    |    |')
    for i in range(1,13):
        print('_',end='')
        if i % 4 == 0 and i > 2 and i < 12:
            print(end='|')
            if i > 8:
                break
    print('\n    |    |')
    print('    |    |')
    print()
    print()
linha1 = [0,1,0]
linha2 = [0,0,0]
linha3 = [0,0,0]
linha_cheia = 0
j1 = int(input('Jogador selecione uma linha:\n'))
if j1 == 1:
    for i in linha1:
        if linha1[i] == 0:
            j1 = int(input("selecione uma célula da linha 1:\n"))
            linha1[i].del()
            linha1[i].append(1)
        else:
            print("Esta linha não tem células vagas!")
            break
            

            
        
