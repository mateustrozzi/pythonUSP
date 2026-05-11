a = float(input("Digite o valor de a:\n"))
if a == 0:
    while a == 0:
        a = float(input("Em Bhaskara, o valor de A precisa ser diferente de ZERO!\nDigite o valor diferente de zero!\n"))
b = float(input("Digite o valor de b:\n"))
c = float(input("Digite o valor de c:\n"))

delta = b ** 2 - 4 * a * c
raiz1 = (-b + delta ** 0.5) / (2 * a)
raiz2 = (-b - delta ** 0.5) / (2 * a)
if delta == 0:
    print("a raiz desta equação é",raiz1)
else:
    if delta < 0:
        print("esta equação não possui raízes reais")
    else:
        if raiz1 < raiz2:
            print("as raízes da equação são",raiz1,"e",raiz2)
        else:
            print("as raízes da equação são",raiz2,"e",raiz1)
        
