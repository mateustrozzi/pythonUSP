player_1 = False
player_2 = False
linha1 = [0,0,0]
linha2 = [0,0,0]
linha3 = [0,0,0]

def main():
    p1_x = p2_x = p1_y = p2_y = 4   #inicializa as coordenadas x e y de player 1 e 2 para entrar no while q força uma opção possível
    while not player_1:
        p1_x = int(input("Digite a linha desejada:\n"))
        
        if p1_x < 0 or p1_x > 3:
            print("Opção inválida!")
            while  p1_x < 0 or p1_x > 3:
                p1_x = int(input("Digite a linha válida:\n"))
                break
            
        p1_y = int(input("Digite a coluna desejada:\n"))   
        if p1_y < 0 or p1_y > 3:
            print("Opção inválida")
            while p1_y < 0 or p1_y > 3:
                p1_y = int(input("Digite a coluna válida:\n"))
                break
            
        if verifica(p1_x,p1_y) < 0:
            print("Digite uma opção válida!")
            break
        else:
            player_1 == True
            player_2 = verifica(p1_x, p1_y)
            break
                

def verifica(x,y):
    soma = 0
    if x == 1:        
        for i in range(0,len(linha1)):
            soma = soma + linha1[i]
        if soma >= 3:
            print("Não há colunas vazias nessa linha!")
            return -1
        else:
            if linha1[y - 1] == 1:
                print("Essa coluna já está ocupada!")
                return -2                
            else:
                linha1[y - 1] = 1
                return 1
            
    if x == 2:        
        for i in range(0,len(linha2)):
            soma = soma + linha2[i]
            
        if soma >= 3:
            print("Não há colunas vazias nessa linha!")
            return -1
        else:
            if linha2[y - 1] == 1:
                print("Essa coluna já está ocupada!")
                return -2                
            else:
                linha2[y - 1] = 1
                return 1

    if x == 3:        
        for i in range(0,len(linha3)):
            soma = soma + linha3[i]
        if soma >= 3:
            print("Não há colunas vazias nessa linha!")
            return -1
        else:
            if linha3[y - 1] == 1:
                print("Essa coluna já está ocupada!")
                return -2                
            else:
                linha3[y - 1] = 1
                return 1
                
