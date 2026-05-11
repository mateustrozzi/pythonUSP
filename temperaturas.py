

def MinMax(temperaturas):
    print("A máxima do mês foi:",maxTemp(temperaturas),"Cº")
    print("A mínima do mês foi:",minTemp(temperaturas),"Cº")

def minTemp(temps):
    i = 0
    minimo = temps[0]
    while i < len(temps):
        if temps[i] < minimo:
            minimo = temps[i]
        i += 1
    return minimo

def maxTemp(temps):
    i = 0
    maximo = temps[0]
    while i < len(temps):
        if temps[i] > maximo:
            maximo = temps[i]
        i += 1
    return maximo

###########################################################################
#                       Funções de Teste                                  #
###########################################################################

def teste_comum(flag,temp, valor_esperado):
    if flag == 'min':
        valor_calculado = minTemp(temp)
    elif flag == 'max':
        valor_calculado = maxTemp(temp)
    else:pass
    
    if valor_calculado != valor_esperado:
        print("valor errado para array",temp)
        print("valor esperado era:",valor_esperado)
        print("valor calculado:",valor_calculado)

def _testa_minTemp():
    print("Iniciando testes..")
    valores = [[0],[0,0,0,0,0],[0, ],[12,23,13,25,6,19,40],[0,1,2,3,4,5,6,7,8,9,10],[-2,0,19,-19,40,45,22,56]]
    results = [0,0,0,6,0,-19]
    x = len(valores)
    i = 0
    while i < x:
        teste_comum('min',valores[i],results[i])
        i += 1
    
       
    print("Finalizando testes..")

def _testa_maxTemp(): 
    print("Iniciando testes..")
    valores = [[0],[0,0,0,0,0],[0, ],[12,23,13,25,6,19,40],[0,1,2,3,4,5,6,7,8,9,10],[-2,0,19,-19,40,45,22,56]]
    results = [0,0,0,40,10,56]
    x = len(valores)
    i = 0
    while i < x:
        teste_comum('max',valores[i],results[i])
        i += 1
    
       
    print("Finalizando testes..")
