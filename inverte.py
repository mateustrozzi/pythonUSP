lista = []
x = 1
while x != 0:
    x = int(input("Digite um número:\n"))
    lista.append(x)
lista.reverse()
for i in lista:
    if i == 0:
        continue
    print(i)

