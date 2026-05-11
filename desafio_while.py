x = int(input("Digite uma sequência numérica:\n"))
soma = 0
while x != 0:
    soma = soma + (x % 10)
    x = x // 10
    #print(soma, x)
print("Valor da soma é:", soma)
              
