# escreva o seu programa
par = impar = nulos = positivos = negativos = 0
lista = []
for i in range(7):
    a = int(input("Digite um número:\n"))
    lista.append(a)
for i in lista:
    if i < 0:
        negativos += 1
    elif i >= 0:
        positivos += 1
        
    if i == 0:
        nulos += 1
        continue
    elif i % 2 == 0:
        par += 1
    else:
        impar += 1
print("pares:",par,"\nimpares:",impar,"\nnulos:",nulos,"\nnegativos:",negativos, "\npositivos:",positivos)
lista.sort()
print(lista)
    
