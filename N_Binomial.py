def fatorial(n):
    fat = 1
    while n > 1:
        fat = fat * n
        n -= 1
    return fat

def n_binomial(n, k):
    return fatorial(n) / (fatorial(k)*fatorial(n-k))

def testa_fatorial():
    if fatorial(1) == 1:
        print("ok para 1")
    else:
        print("Erro para 1")
    if fatorial(2) == 2:
        print("ok para 2")
    else:
        print("Erro para 2")
    if fatorial(0) == 1:
        print("ok para 0")
    else:
        print("Erro para 0")
    if fatorial(5) == 120:
        print("ok para 5")
    else:
        print("Erro para 5")
