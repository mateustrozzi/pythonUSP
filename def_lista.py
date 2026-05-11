def remove_repetidos(lista):
    repetidos = []
    x = len(lista) * (-1)
    a = -1
    for i in lista:
        if i not in repetidos:
            repetidos.append(i)
            
    return sorted(repetidos)
lista=remove_repetidos([6,6,100,2,22,2,5,55,5])
