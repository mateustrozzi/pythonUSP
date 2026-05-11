x = int(input("Digite o primeiro número:\n"))
y = int(input("Digite o segundo número:\n"))
w = int(input("Digite o terceiro número:\n"))
z = int(input("Digite o quarto número:\n"))
#d(x,y)=(x1​−x2​)2+(y1​−y2​)2
distancia = (((x - w) ** 2) + ((y - z) ** 2)) ** 0.5
if distancia >= 10:
    print("longe")
else:
    print("perto")
