def n_primos(n):
    if n < 2:
        return n
    primos = []

    for x in range(1,n):
        cont = 0

        for y in range(1,x+1):
            if x % y == 0:
                cont += 1

        if ((cont <= 2) and (cont != 1)):
            primos.append(x)
            
    
    print(primos)
    return len(primos)
