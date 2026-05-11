def primo(n):
    primos = []
    i = 1
    cont = 0
    while n != i:
        if n % i ==0 and i == n:
            cont += 1
            print(cont,i)
            if cont < 2:
                primos.append(n)
        i += 1
    print(primos)
    return primos
def main():
    n = 1
    
    while n != 0:
        n = int(input("Digite uma sequência numérica, tecle ZERO para encerrar:\n"))
        if n < 0:
            n = int(input("Número não pode ser negativo!\nEntre com um número válido:\n"))
        primo(n)
    primos = primo(n)
    print(primos)
