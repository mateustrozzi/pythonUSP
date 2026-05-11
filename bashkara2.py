import math

def delta(a,b,c):
    return b ** 2 - 4 * a * c

def main():
    a_dig = float(input("Digite o valor de A:\n"))
    b_dig = float(input("Digite o valor de B:\n"))
    c_dig = float(input("Digite o valor de C:\n"))
    imprime_raizes(a_dig, b_dig, c_dig)

def imprime_raizes(a, b, c): 
              
    d = delta(a, b, c)
    if d == 0:
        raiz1 = (-b + math.sqrt(d)) / (2 * a)
        print("A única raiz é:",raiz1)                       
    else:
        if d < 0:
            print("Esta equação não possui raízes reais")
        else:
            raiz1 = (-b + math.sqrt(d)) / (2 * a)
            raiz2 = (-b - math.sqrt(d)) / (2 * a)
            print("A primeira raiz é:",raiz1)
            print("A segunda raiz é:",raiz2)

main()
    
